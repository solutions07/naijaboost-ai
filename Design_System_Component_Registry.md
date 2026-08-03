# NaijaBoost AI: Design System Component Registry

This registry serves as the definitive list of all reusable UI components that will be constructed for the Enterprise AI-First Dashboard. All components must strictly adhere to the guidelines established in `Enterprise_Design_System_v1.md`.

## 1. Foundation Components
These are the atomic elements used to build larger structures.
- **`ButtonPrimary`**: Core call-to-action button (Accent background).
- **`ButtonSecondary`**: Outlined button for alternative actions.
- **`ButtonGhost`**: Transparent button for tertiary actions.
- **`IconButton`**: Circular or square button containing only an icon.
- **`TypographyH1` - `TypographyH3`**: Standardized heading wrappers.
- **`TypographyBody`**: Standardized body text wrappers.
- **`StatusBadge`**: Small pill-shaped indicator for states (Success, Warning, Error, Info).
- **`GlassPanel`**: Base container applying the standard glass-morphism blur and border.
- **`Divider`**: Subtle horizontal or vertical rule with 0.05 opacity.

## 2. Form & Input Components
Elements for capturing user intent and data.
- **`ChatInputBar`**: The primary sticky input area for conversational commands.
- **`LanguageSelectorPills`**: Horizontally scrolling selection mechanism.
- **`VoiceDictationButton`**: Micro-interaction button for voice-to-text.
- **`SearchField`**: Standard text input with leading search icon.
- **`AmountInput`**: Specialized numeric input for wallet funding (NGN formatter).

## 3. Conversational Components
Elements specific to the AI chat interface.
- **`UserMessageBubble`**: Slate Navy background, right-aligned chat bubble.
- **`SystemMessageStream`**: Invisible wrapper for AI text responses rendering character-by-character.
- **`ThinkingIndicator`**: Animated pulsing dots indicating AI processing.
- **`SuggestedPromptPill`**: Clickable suggestions appearing in the empty state.

## 4. Inline AI Cards
Dynamic components rendered directly within the conversation stream by the AI.
- **`CampaignProposalCard`**: Displays requested service, quantity, SLA, and total price with a "Confirm" button.
- **`CampaignConfirmationCard`**: Replaces the proposal upon success; displays Order ID.
- **`OrderTrackerCard`**: Live progress bar and status indicator for active dispatch.
- **`WalletTopUpCard`**: Inline prompt asking the user to fund exact deficit amounts via Paystack.
- **`ServiceRecommendationCarousel`**: A horizontally scrollable list of 2-3 recommended services based on the user's past behavior.
- **`ErrorAlertCard`**: Inline block explaining why a prompt failed (e.g., invalid URL, provider offline).

## 5. Structural Layout Components
Macro-level components defining the application skeleton.
- **`MainChatCanvas`**: The centralized 800px max-width container for the conversation.
- **`SidebarNavigation`**: Collapsible left-side menu housing history and settings.
- **`TopAppBar`**: Minimalist top bar housing the wallet balance and user profile.
- **`WalletDrawer`**: Right-side slide-out panel for detailed financial history and deposit forms.
- **`MobileBottomSheet`**: Slide-up modal component for mobile viewports replacing centered modals.

## 6. Feedback & Notification Components
Elements communicating system status to the user.
- **`ToastNotification`**: Top-right slide-in alerts.
- **`SkeletonLoader`**: Shimmering placeholder blocks for data fetching.
- **`GlobalProgressBar`**: Thin, accent-colored loader attached to the top of the viewport during hard navigations.
- **`FullScreenLoader`**: High-blur glass overlay with a spinner for critical blocking actions (e.g., Paystack initialization).
