# Design System Specification: Predictive Intelligence

## 1. Overview & Creative North Star
The Creative North Star for this design system is **"The Clinical Concierge."** 

We are moving away from the "data-heavy dashboard" trope. Instead, we are building a high-fidelity, editorial experience that feels like a private medical consultation in a high-end digital space. We achieve "Predictive Intelligence" not through cluttered charts, but through **Tonal Depth** and **Intentional Asymmetry**. 

By breaking the rigid 12-column grid with overlapping glass layers and generous negative space, we convey a sense of calm authority. The interface should feel like it is breathing—calculating data in the background and presenting only the most vital "Biometric Truths" to the user.

---

## 2. Color Theory & Spatial Architecture
Our palette transitions from the deep, stable foundation of a medical laboratory to the vibrant, kinetic energy of metabolic health.

### The "No-Line" Rule
**Borders are a relic of low-fidelity design.** To maintain a premium, integrated feel, designers are prohibited from using 1px solid borders to define sections. Instead:
- Use **Background Shifts**: Separate a `surface-container-low` section from the main `background` to define a header or footer.
- Use **Tonal Transitions**: Use subtle shifts between `surface-container` tiers to create logical groupings.

### Surface Hierarchy & Nesting
Treat the UI as an optical stack. 
- **Base Layer:** `surface` (#10141a) or `surface-container-lowest` (#0a0e14).
- **Secondary Content:** `surface-container-low` (#181c22).
- **Interactive Cards:** `surface-container` (#1c2026).
- **Floating Modals/Dialogs:** `surface-container-highest` (#31353c) with glass effects.

### The Glass & Gradient Rule
To inject "soul" into the data:
- **Metabolic Glow:** Use a linear gradient for Primary CTAs transitioning from `primary` (#6fffd9) to `on_primary_container` (#00614f) at a 135° angle.
- **Biometric Glass:** For floating overlays, use `surface_variant` at 60% opacity with a `20px` backdrop-blur. This ensures the medical-grade precision feels "high-tech" rather than "flat-tech."

---

## 3. Typography
We utilize a dual-typeface system to balance clinical precision with human-centric readability.

*   **Display & Headlines (Manrope):** Chosen for its geometric purity and modern proportions. Use `display-lg` and `headline-md` to announce key health milestones. High-contrast scaling (e.g., a huge `display-sm` stat next to a tiny `label-md` unit) creates an editorial, high-end feel.
*   **Body & Titles (Inter):** The workhorse of legibility. Inter is used for all "Data Reading" tasks. Its high x-height ensures that complex metabolic metrics remain legible even at `body-sm` (0.75rem).

**Typography Hierarchy:**
- **Primary Metrics:** `display-sm` (Manrope) - For blood glucose levels or heart rate.
- **Contextual Narratives:** `body-md` (Inter) - For AI-driven insights and health nudges.
- **System Labels:** `label-sm` (Inter, All-Caps, +0.05em tracking) - For timestamps and category tags.

---

## 4. Elevation & Depth
In this design system, elevation is conveyed through **Light and Tone**, never through heavy shadows.

### The Layering Principle
Depth is achieved by "stacking" surface tiers. Place a `surface-container-low` card on a `surface` background to create a soft, natural lift. This mimics the way light hits physical objects in a clean-room environment.

### Ambient Shadows
If a floating effect is required (e.g., a Bottom Sheet or FAB):
- **Shadow Color:** Must be a tinted version of `on_surface` (e.g., `#dfe2eb` at 5% opacity).
- **Properties:** Large blur values (30px - 60px) and zero spread. It should look like an ambient glow, not a drop shadow.

### The "Ghost Border" Fallback
If accessibility requires a container boundary, use a **Ghost Border**: 
- `outline_variant` (#3b4a44) at **15% opacity**. 
- Never use 100% opaque borders; they "trap" the data and ruin the fluidity of the interface.

---

## 5. Components

### Buttons & CTAs
- **Primary:** Gradient fill (`primary` to `primary_container`). `md` (0.75rem) roundedness. No border. Text is `on_primary`.
- **Secondary:** Transparent background with a `Ghost Border`. Use `primary` for text.
- **Tertiary (Nudges):** `tertiary_container` (#ffbba8) background with `on_tertiary` (#5f1500) text for high-urgency alerts (e.g., "Glucose Spike Detected").

### Cards & Data Visualization
- **Forbid Dividers:** Do not use lines to separate data points in a list. Use vertical white space (`1.5rem` minimum) or a subtle shift to `surface-container-high`.
- **The "Bio-Glass" Card:** Use for critical health insights. A `surface_variant` fill at 40% opacity with a `16px` blur.

### Inputs & Selection
- **Inputs:** `surface-container-highest` background. When focused, the "Ghost Border" becomes a 1px `primary` border with a soft `primary` outer glow.
- **Chips:** Always use `full` (9999px) roundedness. Filter chips should use `secondary_container` to stay low-profile.

### Specialized Metabolic Components
- **The Predictive Timeline:** A vertical line-based element using `outline` (#84948e). Future "Predicted" data points are rendered as dashed lines with glassmorphic nodes.
- **The Stability Gauge:** A thin arc using `primary` for the "In-Range" zone and `tertiary` for "Alert" zones.

---

## 6. Do's and Don'ts

### Do:
- **Use Intentional Asymmetry:** Align primary stats to the left and secondary insights to the right with different vertical offsets to create an editorial rhythm.
- **Embrace Negative Space:** Give data "room to breathe." If a screen feels crowded, increase the `surface` padding.
- **Color with Purpose:** Use `primary` (#6fffd9) only for healthy states and `tertiary` (#ffe1d9) for warnings. Avoid using these colors for decorative elements.

### Don't:
- **Don't use pure black:** Use `surface` (#10141a) for the deepest blacks to maintain "medical-grade" softness.
- **Don't use standard shadows:** Avoid the default "Material Design" shadows. They feel too "app-like" and not "clinical-grade."
- **Don't use Dividers:** Never use a solid line to separate content. Use tonal blocks of `surface-container` levels.