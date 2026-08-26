from rest_framework import serializers

from .models import Article, Category, Tag


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name", "slug"]


class ArticleAuthorSerializer(serializers.Serializer):
    """Minimal author info — never exposes email, permissions, etc."""
    id = serializers.IntegerField()
    name = serializers.SerializerMethodField()

    def get_name(self, obj):
        return obj.get_full_name() or obj.username


class ArticleListSerializer(serializers.ModelSerializer):
    """Lightweight — used for the /insights grid."""
    category = CategorySerializer(read_only=True)
    author = ArticleAuthorSerializer(read_only=True)

    class Meta:
        model = Article
        fields = [
            "id", "title", "slug", "category", "author",
            "excerpt", "featured_image", "published_date",
        ]


class ArticleDetailSerializer(serializers.ModelSerializer):
    """Full record — used for /insights/{slug}/."""
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    author = ArticleAuthorSerializer(read_only=True)

    class Meta:
        model = Article
        fields = [
            "id", "title", "slug", "category", "tags", "author",
            "excerpt", "content", "featured_image", "published_date",
            "seo_title", "seo_description", "created_at", "updated_at",
        ]
