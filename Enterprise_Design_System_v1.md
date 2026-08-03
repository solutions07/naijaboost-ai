# NaijaBoost AI: Enterprise Design System (v1)

## 1. Brand Identity
NaijaBoost AI employs a modern, dark-themed, glass-morphic design tailored for a premium, AI-first Growth Operating System. The palette prioritizes readability during extended chat sessions while using vibrant accents to highlight key conversion actions.

### Color Palette
- **Primary:** `rgba(15, 18, 26, 1)` (Deep Space Black) - Used for the main app canvas.
- **Secondary:** `rgba(28, 32, 45, 1)` (Slate Navy) - Used for secondary panels, chat bubbles from the user.
- **Accent:** `rgba(251, 145, 41, 1)` (Boost Orange) - Primary action color for buttons, active states, and AI highlights.
- **Success:** `#10B981` (Emerald Green) - Order complete, active SLA, successful deposit.
- **Warning:** `#F59E0B` (Amber) - Low balance, pending order, rate limit warnings.
- **Error:** `#EF4444` (Rose Red) - Failed transaction, cancelled order, API error.
- **Backgrounds:** `linear-gradient(135deg, rgba(15, 18, 26, 0.95), rgba(10, 12, 18, 1))`
- **Surface Colors:** `rgba(255, 255, 255, 0.03)` to `rgba(255, 255, 255, 0.08)` for elevated elements (cards, floating bars).

## 2. Typography
The system utilizes modern sans-serif fonts to evoke a clean, technical, and approachable feel.
- **Primary Font:** `Inter` (UI elements, body text, inputs)
- **Secondary Font:** `Outfit` (Headings, brand elements, numeric balances)

### Type Scale
- **Heading 1 (H1):** 2.5rem, Outfit, 700wt
- **Heading 2 (H2):** 2rem, Outfit, 600wt
- **Heading 3 (H3):** 1.5rem, Outfit, 600wt
- **Body Large:** 1.125rem, Inter, 400wt
- **Body Base:** 1rem, Inter, 400wt
- **Body Small:** 0.875rem, Inter, 400wt (Used for timestamps, meta data)

### Specific Usages
- **AI Response Typography:** Body Base, 1.6 line-height for optimal reading.
- **Card Typography:** Headings use H3, descriptions use Body Small.
- **Mobile Typography:** All heading sizes reduce by 20% on viewports < 768px.
- **Spacing Rules:** 1.5rem bottom margin for headings; 1rem bottom margin for paragraphs.

## 3. Glass Design Language
All elevated surfaces use a standardized glass-morphism effect to create depth without relying on harsh solid borders.

- **Glass Intensity (Background):** `rgba(255, 255, 255, 0.02)` for low elevation, `rgba(0, 0, 0, 0.4)` for deep contrast.
- **Blur:** `backdrop-filter: blur(12px)` for standard panels; `blur(24px)` for critical modals.
- **Border Opacity:** `1px solid rgba(255, 255, 255, 0.05)` for neutral cards; `1px solid rgba(251, 145, 41, 0.2)` for accent cards.
- **Shadow Rules:** `box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3)`
- **Hover Rules:** On hover, increase background opacity by `0.02` and border opacity to `0.15`.
- **Elevation:** 
  - Level 1: Inline cards (Low shadow, no blur).
  - Level 2: Command/Input bar (Medium shadow, 12px blur).
  - Level 3: Modals/Drawers (High shadow, 24px blur).

## 4. Component Standards

- **Buttons:** 12px border radius. Minimum height 48px. 
  - *Primary:* Solid Accent background, white text.
  - *Secondary:* Transparent background, Accent border, Accent text.
- **Cards:** 16px border radius, 24px padding. Level 1 Glass elevation.
- **Conversation Bubbles:**
  - *User:* Right-aligned, Slate Navy background, 16px radius (with 4px bottom-right radius).
  - *AI:* Left-aligned, transparent background, relies on standard text layout.
- **Inline Cards (AI, Wallet, Campaign):** Rendered within the AI response stream. Must not exceed 600px width.
- **Input Boxes:** 12px border radius, 48px height, 16px padding.
- **Search Fields:** Accompanied by a leading search icon.
- **Language Selector:** Horizontal scrollable pills above the input area.
- **Voice Button:** Circular, 48x48px, embedded inside the input field on the right edge.
- **Floating Actions:** Minimum tap target 48x48px.
- **Status Badges:** 6px radius, bold uppercase font (0.75rem), low-opacity background of the respective status color.
- **Notifications:** Toast style, top-right slide-in, Level 3 elevation.

## 5. Motion System
Motion should feel snappy, intelligent, and unobtrusive.
- **Animation Duration:** `200ms` for micro-interactions (hovers, button presses); `300ms` for structural changes (modals, drawers).
- **Easing:** `cubic-bezier(0.4, 0, 0.2, 1)` for all transitions.
- **Hover Transitions:** Smoothly crossfade backgrounds and scale up by `1.02`.
- **Panel Slide Rules:** Sidebars slide in from the left (`translateX(-100%)` to `0`). Drawers slide in from the right.
- **Modal Rules:** Fade in (`opacity 0 to 1`) and scale up (`0.95 to 1`).
- **Conversation Animation:** AI text streams in character-by-character. Inline cards fade in and slide up slightly (`translateY(10px)` to `0`).
- **Loading Animation:** Subtle pulsing glow (Accent color) on the input bar submit button.
- **Skeleton Loading:** Shimmer effect (`linear-gradient` moving left to right over 1.5s) for data fetching.

## 6. Responsive Standards
- **Desktop (>= 1200px):** 3-column structural potential (Left Sidebar, Center Canvas, Right Drawer).
- **Laptop (>= 992px):** Sidebar remains visible. Right Drawer becomes an overlay.
- **Tablet (>= 768px):** Sidebar collapses to icons only or behind a hamburger menu.
- **Mobile (< 768px):** 100% width canvas. Bottom sheet modals replace centered modals.
- **Large Mobile:** Standard mobile rules apply.
- **Minimum Spacing:** 16px padding on mobile device edges.
- **Maximum Widths:** The AI conversation canvas max-width is strictly capped at `800px` for optimal reading tracking.
- **Safe Areas:** Account for iOS bottom safe area inset for the sticky chat input bar.

## 7. Iconography
- **Official Style:** Line/Stroke icons (e.g., Lucide, Feather, or Heroicons Outline).
- **Icon Sizing:** 20x20px for inline text; 24x24px for primary navigation/actions.
- **Stroke Weight:** 1.5px to 2px consistent across all icons.
- **Corner Radius:** Rounded caps and joins.
- **Spacing:** Minimum 8px gap between an icon and its adjacent text.

## 8. AI Workspace Standards
- **Conversation Width:** Centered, maximum 800px width.
- **Message Spacing:** 24px vertical margin between messages.
- **Inline Proposal Cards:** Displays Service Name, Delivery Time, and Price side-by-side. Includes a prominent "Confirm Order" button.
- **Recommendation Cards:** Carousels of 2-3 horizontally scrolling cards.
- **Confirmation Cards:** Replaces the Proposal Card upon successful order, showing Order ID and a link to the Tracker.
- **Wallet Request Cards:** Prompts the user to deposit exact missing funds via Paystack inline.
- **Progress Cards:** Live progress bar updating via WebSocket.
- **Success/Error Cards:** Clear, color-coded inline alerts explaining the result of an action.
