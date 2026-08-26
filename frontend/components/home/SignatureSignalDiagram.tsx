import styles from "./SignatureSignalDiagram.module.css";

/**
 * The signature element (per the frontend-design brief: spend boldness
 * in one place). Rather than a generic gradient blob or abstract mesh,
 * this literally spells out the company's acronym as a PCB trace —
 * Zero-Trust, Offensive, Electrical, Telecom, Enterprise, Breach —
 * with a flowing "signal" animation along the trace. It's a server
 * component; the animation is pure CSS (see the module), so no client
 * JS is needed and prefers-reduced-motion is handled once, globally,
 * in app/globals.css rather than re-implemented per component.
 */
const NODES = [
  { letter: "Z", label: "Zero-Trust", x: 40, y: 60 },
  { letter: "O", label: "Offensive", x: 180, y: 60 },
  { letter: "E", label: "Electrical", x: 180, y: 200 },
  { letter: "T", label: "Telecom", x: 320, y: 200 },
  { letter: "E", label: "Enterprise", x: 320, y: 320 },
  { letter: "B", label: "Breach", x: 460, y: 320 },
] as const;

const TRACE_PATH = "M10,60 H40 H180 V200 H320 V320 H460 H510";

export default function SignatureSignalDiagram({ className }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 520 380"
      className={className}
      role="img"
      aria-label="Diagram of the ZOETEB acronym — Zero-Trust, Offensive, Electrical, Telecom, Enterprise, Breach — rendered as a connected circuit trace"
    >
      {/* Fine grid backdrop, matching the page's own grid texture at a smaller scale */}
      <defs>
        <pattern id="diagram-grid" width="20" height="20" patternUnits="userSpaceOnUse">
          <path d="M20 0 H0 V20" fill="none" stroke="#1A2230" strokeWidth="1" />
        </pattern>
      </defs>
      <rect x="0" y="0" width="520" height="380" fill="url(#diagram-grid)" opacity="0.5" />

      {/* Base trace — static, dim */}
      <path d={TRACE_PATH} fill="none" stroke="#2F6FED" strokeOpacity="0.35" strokeWidth="2" />
      {/* Overlay trace — animated flowing signal */}
      <path d={TRACE_PATH} fill="none" stroke="#22D3C0" strokeWidth="2" className={styles.flowingSignal} />

      {NODES.map((node, i) => (
        <g key={`${node.letter}-${i}`}>
          <rect
            x={node.x - 28}
            y={node.y - 28}
            width={56}
            height={56}
            rx={8}
            fill="#121822"
            stroke="#232B3A"
            strokeWidth="1.5"
          />
          <rect
            x={node.x - 28}
            y={node.y - 28}
            width={56}
            height={56}
            rx={8}
            fill="none"
            stroke="#22D3C0"
            strokeOpacity="0.25"
            strokeWidth="1"
          />
          <text
            x={node.x}
            y={node.y + 8}
            textAnchor="middle"
            fontFamily="var(--font-space-grotesk)"
            fontSize="22"
            fontWeight="600"
            fill="#EAF0F6"
          >
            {node.letter}
          </text>
          <text
            x={node.x}
            y={node.y + 46}
            textAnchor="middle"
            fontFamily="var(--font-ibm-plex-mono)"
            fontSize="9"
            letterSpacing="0.05em"
            fill="#5C6779"
          >
            {node.label.toUpperCase()}
          </text>
        </g>
      ))}
    </svg>
  );
}
