from django_filters import rest_framework as django_filters
from rest_framework import viewsets

from apps.core.permissions import IsArticleManagerOrReadOnly

from .models import Article
from .serializers import ArticleDetailSerializer, ArticleListSerializer


class ArticleFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name="category__slug")
    tag = django_filters.CharFilter(field_name="tags__slug")
    author = django_filters.CharFilter(field_name="author__username")

    class Meta:
        model = Article
        fields = ["category", "tag", "author"]


class ArticleViewSet(viewsets.ModelViewSet):
    """
    GET  /api/articles/          -> publicly visible articles (or all statuses, for editors+)
    GET  /api/articles/{slug}/   -> single article
    Supports ?category=, ?tag=, ?author=, ?search=

    Visibility uses Article.visible_q() — the single source of truth for
    "published, or scheduled and due" — rather than a copy of that logic
    here (see the model for why a property alone isn't enough).
    """
    lookup_field = "slug"
    permission_classes = [IsArticleManagerOrReadOnly]
    filterset_class = ArticleFilter
    search_fields = ["title", "excerpt", "content"]
    ordering_fields = ["published_date", "title"]
    ordering = ["-published_date"]

    def get_queryset(self):
        qs = Article.objects.select_related("category", "author").prefetch_related("tags")
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_articles", False):
            return qs
        return qs.filter(Article.visible_q())

    def get_serializer_class(self):
        return ArticleDetailSerializer if self.action == "retrieve" else ArticleListSerializer
