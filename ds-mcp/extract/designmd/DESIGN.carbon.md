---
version: alpha
name: "Carbon Design System 1.123.0"
description: "Tokens and React components of @carbon/react 1.123.0, generated from the package."
omitted:
  - section: rounded
    reason: "Not published as tokens by the package"
  - section: motion
    reason: "Not included in this experiment"
---

# Carbon Design System

## Overview

Build the user interface with the React components of `@carbon/react` 1.123.0. Import them from `@carbon/react`. Use the design tokens below for colours, spacing and type instead of hard-coded values. Use a component of the system when one exists for the element.

## Colors

Each colour token is a CSS custom property of the system. Use it as `var(--<name>)` with the `--cds-` prefix (for example `var(--cds-text-primary)`). `primary` is `--cds-button-primary`.

```yaml
colors:
  primary: "#0f62fe"
  ai-aura-end: "rgba(255, 255, 255, 0)"
  ai-aura-hover-background: "#edf5ff"
  ai-aura-hover-end: "rgba(255, 255, 255, 0)"
  ai-aura-hover-start: "rgba(69, 137, 255, 0.32)"
  ai-aura-start: "rgba(69, 137, 255, 0.1)"
  ai-aura-start-sm: "rgba(69, 137, 255, 0.16)"
  ai-border-end: "#78a9ff"
  ai-border-start: "rgba(166, 200, 255, 0.64)"
  ai-border-strong: "#4589ff"
  ai-drop-shadow: "rgba(15, 98, 254, 0.1)"
  ai-inner-shadow: "rgba(69, 137, 255, 0.1)"
  ai-overlay: "rgba(0, 17, 65, 0.5)"
  ai-popover-background: "#ffffff"
  ai-popover-caret-bottom: "#78a9ff"
  ai-popover-caret-bottom-background: "#eaf1ff"
  ai-popover-caret-bottom-background-actions: "#e9effa"
  ai-popover-caret-center: "#a0c3ff"
  ai-popover-shadow-outer-01: "rgba(0, 67, 206, 0.06)"
  ai-popover-shadow-outer-02: "rgba(0, 0, 0, 0.04)"
  ai-skeleton-background: "#d0e2ff"
  ai-skeleton-element-background: "#4589ff"
  background: "#ffffff"
  background-active: "rgba(141, 141, 141, 0.5)"
  background-brand: "#0f62fe"
  background-hover: "rgba(141, 141, 141, 0.12)"
  background-inverse: "#393939"
  background-inverse-hover: "#474747"
  background-selected: "rgba(141, 141, 141, 0.2)"
  background-selected-hover: "rgba(141, 141, 141, 0.32)"
  border-disabled: "#c6c6c6"
  border-interactive: "#0f62fe"
  border-inverse: "#161616"
  border-strong: "#8d8d8d"
  border-strong-01: "#8d8d8d"
  border-strong-02: "#8d8d8d"
  border-strong-03: "#8d8d8d"
  border-subtle: "#e0e0e0"
  border-subtle-00: "#e0e0e0"
  border-subtle-01: "#c6c6c6"
  border-subtle-02: "#e0e0e0"
  border-subtle-03: "#c6c6c6"
  border-subtle-selected: "#c6c6c6"
  border-subtle-selected-01: "#c6c6c6"
  border-subtle-selected-02: "#c6c6c6"
  border-subtle-selected-03: "#c6c6c6"
  border-tile: "#c6c6c6"
  border-tile-01: "#c6c6c6"
  border-tile-02: "#a8a8a8"
  border-tile-03: "#c6c6c6"
  button-danger-active: "#750e13"
  button-danger-hover: "#b81921"
  button-danger-primary: "#da1e28"
  button-danger-secondary: "#da1e28"
  button-disabled: "#c6c6c6"
  button-primary: "#0f62fe"
  button-primary-active: "#002d9c"
  button-primary-hover: "#0050e6"
  button-secondary: "#393939"
  button-secondary-active: "#6f6f6f"
  button-secondary-hover: "#474747"
  button-separator: "#e0e0e0"
  button-tertiary: "#0f62fe"
  button-tertiary-active: "#002d9c"
  button-tertiary-hover: "#0050e6"
  chat-avatar-agent: "#393939"
  chat-avatar-bot: "#6f6f6f"
  chat-avatar-user: "#0f62fe"
  chat-bubble-agent: "#ffffff"
  chat-bubble-agent-text: "#161616"
  chat-bubble-border: "#e0e0e0"
  chat-bubble-user: "#e0e0e0"
  chat-bubble-user-text: "#161616"
  chat-button: "#0f62fe"
  chat-button-active: "rgba(141, 141, 141, 0.5)"
  chat-button-hover: "rgba(141, 141, 141, 0.12)"
  chat-button-selected: "rgba(141, 141, 141, 0.2)"
  chat-button-text-hover: "#0043ce"
  chat-button-text-selected: "#525252"
  chat-header-background: "#ffffff"
  chat-header-text: "#161616"
  chat-prompt-background: "#ffffff"
  chat-prompt-border-end: "rgba(244, 244, 244, 0)"
  chat-prompt-border-start: "#f4f4f4"
  chat-prompt-text: "#161616"
  chat-shell-background: "#ffffff"
  field: "#f4f4f4"
  field-01: "#f4f4f4"
  field-02: "#ffffff"
  field-03: "#f4f4f4"
  field-hover: "#e8e8e8"
  field-hover-01: "#e8e8e8"
  field-hover-02: "#e8e8e8"
  field-hover-03: "#e8e8e8"
  focus: "#0f62fe"
  focus-inset: "#ffffff"
  focus-inverse: "#ffffff"
  highlight: "#d0e2ff"
  icon-disabled: "rgba(22, 22, 22, 0.25)"
  icon-interactive: "#0f62fe"
  icon-inverse: "#ffffff"
  icon-on-color: "#ffffff"
  icon-on-color-disabled: "#8d8d8d"
  icon-primary: "#161616"
  icon-secondary: "#525252"
  interactive: "#0f62fe"
  layer: "#f4f4f4"
  layer-01: "#f4f4f4"
  layer-02: "#ffffff"
  layer-03: "#f4f4f4"
  layer-accent: "#e0e0e0"
  layer-accent-01: "#e0e0e0"
  layer-accent-02: "#e0e0e0"
  layer-accent-03: "#e0e0e0"
  layer-accent-active: "#a8a8a8"
  layer-accent-active-01: "#a8a8a8"
  layer-accent-active-02: "#a8a8a8"
  layer-accent-active-03: "#a8a8a8"
  layer-accent-hover: "#d1d1d1"
  layer-accent-hover-01: "#d1d1d1"
  layer-accent-hover-02: "#d1d1d1"
  layer-accent-hover-03: "#d1d1d1"
  layer-active: "#c6c6c6"
  layer-active-01: "#c6c6c6"
  layer-active-02: "#c6c6c6"
  layer-active-03: "#c6c6c6"
  layer-background: "#ffffff"
  layer-background-01: "#ffffff"
  layer-background-02: "#f4f4f4"
  layer-background-03: "#ffffff"
  layer-hover: "#e8e8e8"
  layer-hover-01: "#e8e8e8"
  layer-hover-02: "#e8e8e8"
  layer-hover-03: "#e8e8e8"
  layer-selected: "#e0e0e0"
  layer-selected-01: "#e0e0e0"
  layer-selected-02: "#e0e0e0"
  layer-selected-03: "#e0e0e0"
  layer-selected-disabled: "#8d8d8d"
  layer-selected-hover: "#d1d1d1"
  layer-selected-hover-01: "#d1d1d1"
  layer-selected-hover-02: "#d1d1d1"
  layer-selected-hover-03: "#d1d1d1"
  layer-selected-inverse: "#161616"
  link-inverse: "#78a9ff"
  link-inverse-active: "#f4f4f4"
  link-inverse-hover: "#a6c8ff"
  link-inverse-visited: "#be95ff"
  link-primary: "#0f62fe"
  link-primary-hover: "#0043ce"
  link-secondary: "#0043ce"
  link-visited: "#8a3ffc"
  notification-action-hover: "#ffffff"
  notification-action-tertiary-inverse: "#ffffff"
  notification-action-tertiary-inverse-active: "#c6c6c6"
  notification-action-tertiary-inverse-hover: "#f4f4f4"
  notification-action-tertiary-inverse-text: "#161616"
  notification-action-tertiary-inverse-text-on-color-disabled: "rgba(255, 255, 255, 0.25)"
  notification-background-error: "#fff1f1"
  notification-background-info: "#edf5ff"
  notification-background-success: "#defbe6"
  notification-background-warning: "#fcf4d6"
  overlay: "rgba(0, 0, 0, 0.6)"
  skeleton-background: "#e8e8e8"
  skeleton-element: "#c6c6c6"
  support-caution-major: "#ff832b"
  support-caution-minor: "#f1c21b"
  support-caution-undefined: "#8a3ffc"
  support-error: "#da1e28"
  support-error-inverse: "#fa4d56"
  support-info: "#0043ce"
  support-info-inverse: "#4589ff"
  support-success: "#24a148"
  support-success-inverse: "#42be65"
  support-warning: "#f1c21b"
  support-warning-inverse: "#f1c21b"
  syntax-angle-bracket: "#697077"
  syntax-annotation: "#007d79"
  syntax-arithmetic-operator: "#343a3f"
  syntax-atom: "#161616"
  syntax-attribute: "#00539a"
  syntax-attribute-name: "#00539a"
  syntax-attribute-value: "#161616"
  syntax-bitwise-operator: "#343a3f"
  syntax-block-comment: "#198038"
  syntax-bool: "#161616"
  syntax-brace: "#343a3f"
  syntax-bracket: "#343a3f"
  syntax-character: "#161616"
  syntax-class-name: "#007d79"
  syntax-color: "#161616"
  syntax-comment: "#198038"
  syntax-compare-operator: "#343a3f"
  syntax-constant: "#0f62fe"
  syntax-content: "#161616"
  syntax-content-separator: "#343a3f"
  syntax-control-keyword: "#6929c4"
  syntax-control-operator: "#6929c4"
  syntax-definition: "#00539a"
  syntax-definition-keyword: "#00539a"
  syntax-definition-operator: "#00539a"
  syntax-deleted: "#ffd7d9"
  syntax-deref-operator: "#343a3f"
  syntax-doc-comment: "#198038"
  syntax-doc-string: "#161616"
  syntax-document-meta: "#198038"
  syntax-emphasis: "#161616"
  syntax-escape: "#343a3f"
  syntax-float: "#198038"
  syntax-function: "#8e6a00"
  syntax-heading: "#00539a"
  syntax-heading-1: "#00539a"
  syntax-heading-2: "#00539a"
  syntax-heading-3: "#00539a"
  syntax-heading-4: "#00539a"
  syntax-heading-5: "#00539a"
  syntax-heading-6: "#00539a"
  syntax-inserted: "#a7f0ba"
  syntax-integer: "#198038"
  syntax-invalid: "#da1e28"
  syntax-keyword: "#0f62fe"
  syntax-label-name: "#0f62fe"
  syntax-line-comment: "#198038"
  syntax-link: "#0f62fe"
  syntax-list: "#161616"
  syntax-literal: "#161616"
  syntax-local: "#0f62fe"
  syntax-logic-operator: "#343a3f"
  syntax-macro-name: "#161616"
  syntax-meta: "#198038"
  syntax-modifier: "#0f62fe"
  syntax-module-keyword: "#6929c4"
  syntax-monospace: "#161616"
  syntax-name: "#0f62fe"
  syntax-namespace: "#007d79"
  syntax-null: "#161616"
  syntax-number: "#198038"
  syntax-operator: "#343a3f"
  syntax-operator-keyword: "#0f62fe"
  syntax-paren: "#343a3f"
  syntax-processing-instruction: "#161616"
  syntax-property-name: "#00539a"
  syntax-punctuation: "#343a3f"
  syntax-quote: "#198038"
  syntax-regexp: "#6929c4"
  syntax-self: "#007d79"
  syntax-separator: "#343a3f"
  syntax-special: "#0f62fe"
  syntax-special-string: "#8a3ffc"
  syntax-square-bracket: "#343a3f"
  syntax-standard: "#0f62fe"
  syntax-strikethrough: "#161616"
  syntax-string: "#161616"
  syntax-strong: "#161616"
  syntax-tag: "#007d79"
  syntax-tag-name: "#007d79"
  syntax-type: "#007d79"
  syntax-type-name: "#007d79"
  syntax-type-operator: "#007d79"
  syntax-unit: "#198038"
  syntax-update-operator: "#343a3f"
  syntax-url: "#343a3f"
  syntax-variable: "#0f62fe"
  syntax-variable-name: "#0f62fe"
  tag-background-blue: "#d0e2ff"
  tag-background-cool-gray: "#dde1e6"
  tag-background-cyan: "#bae6ff"
  tag-background-gray: "#e0e0e0"
  tag-background-green: "#a7f0ba"
  tag-background-magenta: "#ffd6e8"
  tag-background-purple: "#e8daff"
  tag-background-red: "#ffd7d9"
  tag-background-teal: "#9ef0f0"
  tag-background-warm-gray: "#e5e0df"
  tag-border-blue: "#78a9ff"
  tag-border-cool-gray: "#a2a9b0"
  tag-border-cyan: "#33b1ff"
  tag-border-gray: "#a8a8a8"
  tag-border-green: "#42be65"
  tag-border-magenta: "#ff7eb6"
  tag-border-purple: "#be95ff"
  tag-border-red: "#ff8389"
  tag-border-teal: "#08bdba"
  tag-border-warm-gray: "#ada8a8"
  tag-color-blue: "#0043ce"
  tag-color-cool-gray: "#121619"
  tag-color-cyan: "#00539a"
  tag-color-gray: "#161616"
  tag-color-green: "#0e6027"
  tag-color-magenta: "#9f1853"
  tag-color-purple: "#6929c4"
  tag-color-red: "#a2191f"
  tag-color-teal: "#005d5d"
  tag-color-warm-gray: "#171414"
  tag-hover-blue: "#b8d3ff"
  tag-hover-cool-gray: "#cdd3da"
  tag-hover-cyan: "#99daff"
  tag-hover-gray: "#d1d1d1"
  tag-hover-green: "#74e792"
  tag-hover-magenta: "#ffbdda"
  tag-hover-purple: "#dcc7ff"
  tag-hover-red: "#ffc2c5"
  tag-hover-teal: "#57e5e5"
  tag-hover-warm-gray: "#d8d0cf"
  text-disabled: "rgba(22, 22, 22, 0.25)"
  text-error: "#da1e28"
  text-helper: "#6f6f6f"
  text-inverse: "#ffffff"
  text-on-color: "#ffffff"
  text-on-color-disabled: "#8d8d8d"
  text-placeholder: "rgba(22, 22, 22, 0.4)"
  text-primary: "#161616"
  text-secondary: "#525252"
  toggle-off: "#8d8d8d"
```

## Typography

Carbon type styles. They are not CSS custom properties: apply the values, or use Carbon components (for example `Heading`).

```yaml
typography:
  body-01:
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.42857
    letterSpacing: "0.16px"
  body-02:
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
  body-compact-01:
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.28572
    letterSpacing: "0.16px"
  body-compact-02:
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.375
  body-long-01:
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.42857
    letterSpacing: "0.16px"
  body-long-02:
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
  body-short-01:
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.28572
    letterSpacing: "0.16px"
  body-short-02:
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.375
  caption-01:
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1.33333
    letterSpacing: "0.32px"
  caption-02:
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.28572
    letterSpacing: "0.32px"
  code-01:
    fontFamily: "'IBM Plex Mono', 'Menlo', 'DejaVu Sans Mono', 'Bitstream Vera Sans Mono', Courier, monospace"
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1.33333
    letterSpacing: "0.32px"
  code-02:
    fontFamily: "'IBM Plex Mono', 'Menlo', 'DejaVu Sans Mono', 'Bitstream Vera Sans Mono', Courier, monospace"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.42857
    letterSpacing: "0.32px"
  display-01:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.19
  display-02:
    fontSize: "2.625rem"
    fontWeight: 600
    lineHeight: 1.19
  display-03:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.19
  display-04:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.19
  expressive-heading-01:
    fontSize: "0.875rem"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "0.16px"
  expressive-heading-02:
    fontSize: "1rem"
    fontWeight: 600
    lineHeight: 1.5
  expressive-heading-03:
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.4
  expressive-heading-04:
    fontSize: "1.75rem"
    fontWeight: 400
    lineHeight: 1.28572
  expressive-heading-05:
    fontSize: "2rem"
    fontWeight: 400
    lineHeight: 1.25
  expressive-heading-06:
    fontSize: "2rem"
    fontWeight: 600
    lineHeight: 1.25
  expressive-paragraph-01:
    fontSize: "1.5rem"
    fontWeight: 300
    lineHeight: 1.334
  fluid-display-01:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.19
  fluid-display-02:
    fontSize: "2.625rem"
    fontWeight: 600
    lineHeight: 1.19
  fluid-display-03:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.19
  fluid-display-04:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.19
  fluid-heading-03:
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.4
  fluid-heading-04:
    fontSize: "1.75rem"
    fontWeight: 400
    lineHeight: 1.28572
  fluid-heading-05:
    fontSize: "2rem"
    fontWeight: 400
    lineHeight: 1.25
  fluid-heading-06:
    fontSize: "2rem"
    fontWeight: 600
    lineHeight: 1.25
  fluid-paragraph-01:
    fontSize: "1.5rem"
    fontWeight: 300
    lineHeight: 1.334
  fluid-quotation-01:
    fontFamily: "'IBM Plex Serif', 'Georgia', Times, serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.3
  fluid-quotation-02:
    fontFamily: "'IBM Plex Serif', 'Georgia', Times, serif"
    fontSize: "2rem"
    fontWeight: 300
    lineHeight: 1.25
  heading-01:
    fontSize: "0.875rem"
    fontWeight: 600
    lineHeight: 1.42857
    letterSpacing: "0.16px"
  heading-02:
    fontSize: "1rem"
    fontWeight: 600
    lineHeight: 1.5
  heading-03:
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.4
  heading-04:
    fontSize: "1.75rem"
    fontWeight: 400
    lineHeight: 1.28572
  heading-05:
    fontSize: "2rem"
    fontWeight: 400
    lineHeight: 1.25
  heading-06:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.199
  heading-07:
    fontSize: "3.375rem"
    fontWeight: 300
    lineHeight: 1.199
  heading-compact-01:
    fontSize: "0.875rem"
    fontWeight: 600
    lineHeight: 1.28572
    letterSpacing: "0.16px"
  heading-compact-02:
    fontSize: "1rem"
    fontWeight: 600
    lineHeight: 1.375
  helper-text-01:
    fontSize: "0.75rem"
    lineHeight: 1.33333
    letterSpacing: "0.32px"
  helper-text-02:
    fontSize: "0.875rem"
    lineHeight: 1.28572
    letterSpacing: "0.16px"
  label-01:
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1.33333
    letterSpacing: "0.32px"
  label-02:
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.28572
    letterSpacing: "0.16px"
  legal-01:
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1.33333
    letterSpacing: "0.32px"
  legal-02:
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.28572
    letterSpacing: "0.16px"
  productive-heading-01:
    fontSize: "0.875rem"
    fontWeight: 600
    lineHeight: 1.28572
    letterSpacing: "0.16px"
  productive-heading-02:
    fontSize: "1rem"
    fontWeight: 600
    lineHeight: 1.375
  productive-heading-03:
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.4
  productive-heading-04:
    fontSize: "1.75rem"
    fontWeight: 400
    lineHeight: 1.28572
  productive-heading-05:
    fontSize: "2rem"
    fontWeight: 400
    lineHeight: 1.25
  productive-heading-06:
    fontSize: "2.625rem"
    fontWeight: 300
    lineHeight: 1.199
  productive-heading-07:
    fontSize: "3.375rem"
    fontWeight: 300
    lineHeight: 1.199
  quotation-01:
    fontFamily: "'IBM Plex Serif', 'Georgia', Times, serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.3
  quotation-02:
    fontFamily: "'IBM Plex Serif', 'Georgia', Times, serif"
    fontSize: "2rem"
    fontWeight: 300
    lineHeight: 1.25
```

## Layout

Spacing scale `$spacing-01` to `$spacing-13` (values below; no CSS custom property). Layout tokens with the `--cds-` prefix are CSS custom properties. Use the `Grid` and `Column` components for page layout.

```yaml
spacing:
  spacing-01: "0.125rem"
  spacing-02: "0.25rem"
  spacing-03: "0.5rem"
  spacing-04: "0.75rem"
  spacing-05: "1rem"
  spacing-06: "1.5rem"
  spacing-07: "2rem"
  spacing-08: "2.5rem"
  spacing-09: "3rem"
  spacing-10: "4rem"
  spacing-11: "5rem"
  spacing-12: "6rem"
  spacing-13: "10rem"
  layout-density-padding-inline-condensed: "0.5rem"
  layout-density-padding-inline-min: "0px"
  layout-density-padding-inline-normal: "1rem"
  layout-size-height-2xl: "5rem"
  layout-size-height-lg: "3rem"
  layout-size-height-md: "2.5rem"
  layout-size-height-min: "0px"
  layout-size-height-sm: "2rem"
  layout-size-height-xl: "4rem"
  layout-size-height-xs: "1.5rem"
  layout-size-icon-gap-2xl: "0.75rem"
  layout-size-icon-gap-lg: "0.75rem"
  layout-size-icon-gap-md: "0.5rem"
  layout-size-icon-gap-min: "0px"
  layout-size-icon-gap-sm: "0.5rem"
  layout-size-icon-gap-xl: "0.75rem"
  layout-size-icon-gap-xs: "0.25rem"
```

## Elevation & Depth

- `--cds-shadow`: `rgba(0, 0, 0, 0.3)`

## Components

316 components. Import: `import { Name } from '@carbon/react';`. Compound components (`Parent.Child`) are used as members of the parent. For each component: required props first, then the other own props. HTML attributes are accepted and not listed.

- `Accordion`; props: align, className, children, disabled, isFlush, ordered, size
- `AccordionItem`; props: className, disabled, aria-label, onClick, onHeadingClick, open, renderToggle, title, handleAnimationEnd
- `AccordionSkeleton`; props: align, className, count, isFlush, open, ordered
- `ActionableNotification`; props: actionButtonLabel, aria-label, caption, children, className, closeOnEscape, hideCloseButton, inline, kind, lowContrast, onActionButtonClick, onClose, onCloseButtonClick, role, statusIconDescription, subtitle, title
- `AILabel`; props: AILabelContent, aiText, aiTextLabel, textLabel, kind, onRevertClick, revertActive, revertLabel, size, aria-label, slugLabel, defaultOpen, className, children, align, autoAlign, dropShadow, highContrast, alignmentAxisOffset, backgroundToken, autoAlignBoundary, border, isTabTip, onRequestClose
- `AILabelActions`
- `AILabelContent`
- `AISkeletonIcon`; props: className, style
- `AISkeletonPlaceholder`; props: className
- `AISkeletonText`; props: className, heading, lineCount, paragraph, width
- `AspectRatio`; props: as, className, ratio
- `Breadcrumb`; props: aria-label, className, noTrailingSlash, size
- `BreadcrumbItem`; props: aria-current, className, href, isCurrentPage
- `BreadcrumbSkeleton`; props: className, items, noTrailingSlash, size
- `Button`; props: badgeCount, dangerDescription, hasIconOnly, href, iconDescription, isExpressive, isSelected, kind, rel, renderIcon, size, target, tooltipAlignment, tooltipDropShadow, tooltipHighContrast, tooltipPosition, as, ref
- `ButtonSet`; props: fluid, stacked
- `ButtonSkeleton`; props: href, size
- `Callout`; props: actionButtonLabel, children, className, kind, lowContrast, onActionButtonClick, statusIconDescription, subtitle, title, titleId
- `Checkbox` — required: id, labelText; props: decorator, defaultChecked, disabled, helperText, hideLabel, indeterminate, invalid, invalidText, warn, warnText, onChange, onClick
- `CheckboxGroup` — required: legendText; props: children, className, decorator, helperText, invalid, invalidText, legendId, orientation, readOnly, disabled, warn, warnText
- `CheckboxSkeleton`
- `ClassPrefix` — required: prefix
- `ClickableTile`; props: children, className, decorator, clicked, disabled, hasRoundedCorners, href, renderIcon, onClick, onKeyDown, rel
- `Coachmark` — required: children; props: align, caret, className, dropShadow, floating, highContrast, launcherButtonRef, onClose, open, position, preventCloseOnClickOutside, selectorPrimaryFocus
- `Coachmark.Content` — required: children; props: aria-label, className
- `Coachmark.ContentBody` — required: children; props: className
- `Coachmark.ContentHeader`; props: children, className, closeIconDescription, dragAriaLabel, dragIconDescription
- `CoachmarkBeacon` — required: label; props: id, buttonProps, className, kind
- `CoachmarkTagline` — required: title; props: buttonProps, className, closeIconDescription, isOpen, onClose
- `CodeSnippet`; props: align, autoAlign, aria-label, ariaLabel, className, copyButtonDescription, copyText, disabled, feedback, feedbackTimeout, hideCopyButton, light, maxCollapsedNumberOfRows, maxExpandedNumberOfRows, minCollapsedNumberOfRows, minExpandedNumberOfRows, onClick, showLessText, showMoreText, type, wrapText
- `CodeSnippetSkeleton`; props: className, type
- `Column`; props: children, className, lg, max, md, sm, xlg, span, as, ref
- `ColumnHang`; props: children, className, as
- `ComboBox` — required: id, items, onChange; props: allowCustomValue, aria-label, autoAlign, className, decorator, direction, disabled, downshiftProps, downshiftActions, helperText, initialSelectedItem, invalid, invalidText, itemToElement, itemToString, onInputChange, onToggleClick, placeholder, readOnly, selectedItem, shouldFilterItem, size, titleText, typeahead, warn, warnText, inputProps, translateWithId
- `ComboButton` — required: children, label; props: className, disabled, menuAlignment, onClick, size, tooltipAlignment, translateWithId
- `ComposedModal`; props: aria-label, aria-labelledby, aria-describedby, children, className, containerClassName, danger, decorator, isFullWidth, launcherButtonRef, onClose, onKeyDown, open, preventCloseOnClickOutside, selectorPrimaryFocus, selectorsFloatingMenus, size
- `ComposedModalPresence` — required: open; props: _autoEnablePresence, _presenceId
- `ContainedList`; props: action, children, className, isInset, kind, label, size
- `ContainedListItem`; props: action, children, className, disabled, onClick, renderIcon
- `Content`; props: className, children, tagName
- `ContentSwitcher` — required: onChange; props: children, className, lowContrast, selectedIndex, selectionMode, size
- `ControlledPasswordInput` — required: id, labelText; props: className, defaultValue, disabled, helperText, hideLabel, hidePasswordLabel, invalid, invalidText, onChange, onClick, placeholder, showPasswordLabel, size, tooltipAlignment, tooltipPosition, value, togglePasswordVisibility, type
- `Copy`; props: align, autoAlign, className, feedback, feedbackTimeout, onAnimationEnd, onClick
- `CopyButton`; props: align, autoAlign, className, feedback, feedbackTimeout, iconDescription, onClick, badgeCount, dangerDescription, hasIconOnly, href, isExpressive, isSelected, kind, rel, renderIcon, size, target, tooltipAlignment, tooltipDropShadow, tooltipHighContrast, tooltipPosition, as, ref
- `DangerButton`; props: badgeCount, dangerDescription, hasIconOnly, href, iconDescription, isExpressive, isSelected, kind, rel, renderIcon, size, target, tooltipAlignment, tooltipDropShadow, tooltipHighContrast, tooltipPosition, as, ref
- `DataTable` — required: headers, rows; props: children, experimentalAutoAlign, filterRows, isSortable, locale, overflowMenuOnHover, radio, size, sortRow, stickyHeader, useStaticWidth, useZebraStyles, translateWithId
- `DataTable.Table`; props: experimentalAutoAlign, className, isSortable, overflowMenuOnHover, size, stickyHeader, useStaticWidth, useZebraStyles, tabIndex
- `DataTable.TableActionList`
- `DataTable.TableBatchAction`; props: hasIconOnly, iconDescription, renderIcon
- `DataTable.TableBatchActions` — required: onCancel, totalSelected; props: children, onSelectAll, shouldShowBatchActions, totalCount, translateWithId
- `DataTable.TableBody`; props: aria-live
- `DataTable.TableCell`; props: children, className, colSpan, hasAILabelHeader, headers
- `DataTable.TableContainer`; props: aiEnabled, decorator, description, stickyHeader, useStaticWidth, title
- `DataTable.TableDecoratorRow`; props: className, decorator
- `DataTable.TableExpandedRow` — required: colSpan
- `DataTable.TableExpandHeader`; props: aria-controls, aria-label, enableToggle, expandIconDescription, isExpanded, onExpand
- `DataTable.TableExpandRow` — required: aria-label, onExpand; props: aria-controls, expandHeader, expandIconDescription, isExpanded, isSelected
- `DataTable.TableHead`
- `DataTable.TableHeader`; props: children, className, colSpan, id, isSortHeader, isSortable, onClick, scope, decorator, sortDirection, translateWithId
- `DataTable.TableRow`; props: className, isExpanded, onExpand, isSelected, expandHeader
- `DataTable.TableSelectAll` — required: id, name, onSelect; props: aria-label, checked, className, disabled, indeterminate
- `DataTable.TableSelectRow` — required: id, name, onSelect; props: aria-label, checked, className, disabled, onChange, radio
- `DataTable.TableSlugRow`; props: className, slug
- `DataTable.TableToolbar`; props: aria-label, children, size
- `DataTable.TableToolbarAction` — required: onClick; props: children, closeMenu
- `DataTable.TableToolbarContent`
- `DataTable.TableToolbarMenu` — required: children; props: aria-label, className, direction, flipped, iconClass, id, iconDescription, light, menuOffset, menuOffsetFlip, menuOptionsClass, onClick, onClose, onOpen, open, renderIcon, selectorPrimaryFocus, size, rel, dangerDescription, align, autoAlign, badgeCount, href, closeOnActivation, defaultOpen, disabled, dropShadow, enterDelayMs, highContrast, isSelected, leaveDelayMs, target, wrapperClasses
- `DataTable.TableToolbarSearch`; props: defaultExpanded, defaultValue, expanded, labelText, onBlur, onChange, onExpand, onFocus, persistent, searchContainerClass, tabIndex, className, id, disabled, size, type, value, autoComplete, placeholder, renderIcon, tooltipAlignment, isExpanded, closeButtonLabelText, onClear, translateWithId
- `DataTableSkeleton`; props: columnCount, headers, rowCount, showHeader, showToolbar, toolbarLabel, size, zebra, className
- `DatePicker` — required: children; props: allowInput, className, closeOnSelect, dateFormat, datePickerType, invalid, light, locale, maxDate, minDate, onChange, onClose, onOpen, readOnly, short, value, warn, nextMonthAriaLabel, prevMonthAriaLabel
- `DatePickerInput` — required: id, labelText; props: datePickerType, decorator, disabled, helperText, hideLabel, invalid, invalidText, onChange, onClick, pattern, placeholder, readOnly, size, type, warn, warnText
- `DatePickerSkeleton`; props: hideLabel, range
- `DefinitionTooltip` — required: children, definition; props: align, autoAlign, className, defaultOpen, id, openOnHover, triggerClassName
- `DismissibleTag`
- `Dropdown` — required: id, items, label, titleText; props: aria-label, autoAlign, decorator, direction, disabled, downshiftProps, helperText, hideLabel, initialSelectedItem, invalid, invalidText, itemToElement, itemToString, onChange, readOnly, renderSelectedItem, selectedItem, size, type, warn, warnText, translateWithId
- `DropdownSkeleton`; props: className, hideLabel, size
- `ErrorBoundary`; props: children, fallback
- `ExpandableSearch` — required: labelText; props: autoComplete, className, closeButtonLabelText, defaultValue, disabled, isExpanded, id, onChange, onClear, onExpand, placeholder, renderIcon, size, tooltipAlignment, type, value
- `ExpandableTile`; props: children, className, decorator, expanded, hasRoundedCorners, id, onClick, onKeyUp, tabIndex, tileCollapsedIconText, tileCollapsedLabel, tileExpandedIconText, tileExpandedLabel, tileMaxHeight, tilePadding
- `FeatureFlags`; props: children, enableV12Release, enableV12TileDefaultIcons, enableV12TileRadioIcons, enableV12Overflowmenu, enableTreeviewControllable, enableFocusWrapWithoutSentinels, enableDialogElement, enableV12DynamicFloatingStyles, enableV12Autoalign, enableEnhancedFileUploader, enablePresence
- `Filename`; props: aria-describedby, iconDescription, disabled, invalid, name, status, tabIndex
- `FileUploader` — required: filenameStatus; props: accept, buttonKind, buttonLabel, className, disabled, iconDescription, labelDescription, labelTitle, maxFileSize, multiple, name, onAddFiles, onChange, onClick, onDelete, size
- `FileUploaderButton`; props: accept, buttonKind, className, disableLabelChanges, disabled, id, labelText, multiple, name, onChange, onClick, role, size, innerRef
- `FileUploaderDropContainer`; props: accept, className, disabled, id, labelText, maxFileSize, multiple, name, onAddFiles, onClick, pattern, required, innerRef
- `FileUploaderItem`; props: align, autoAlign, disabled, errorBody, errorSubject, iconDescription, invalid, name, onAddFiles, onDelete, size, status, uuid
- `FileUploaderSkeleton`; props: className
- `FilterableMultiSelect` — required: id, items; props: autoAlign, className, clearSelectionDescription, clearSelectionText, decorator, direction, disabled, downshiftProps, filterItems, hideLabel, helperText, initialSelectedItems, invalid, invalidText, itemToElement, itemToString, locale, onChange, onInputValueChange, onMenuChange, open, placeholder, readOnly, selectionFeedback, selectedItems, size, titleText, type, useTitleInItem, warn, warnText, inputProps, compareItems, sortItems, translateWithId
- `FlexGrid`; props: align, children, className, condensed, fullWidth, narrow, withRowGap, as, ref
- `FluidComboBox` — required: id, items, label, onChange; props: className, direction, disabled, initialSelectedItem, invalid, invalidText, isCondensed, itemToString, selectedItem, titleText, warn, warnText, allowCustomValue, aria-label, autoAlign, decorator, downshiftProps, downshiftActions, helperText, itemToElement, onInputChange, onToggleClick, placeholder, readOnly, shouldFilterItem, size, typeahead, inputProps, translateWithId
- `FluidComboBoxSkeleton`; props: className
- `FluidDatePicker`; props: children, className, invalid, invalidText, readOnly, warn, warnText
- `FluidDatePickerInput` — required: id, labelText; props: datePickerType, decorator, disabled, helperText, hideLabel, invalid, invalidText, onChange, onClick, pattern, placeholder, readOnly, size, type, warn, warnText
- `FluidDatePickerSkeleton`; props: className, datePickerType
- `FluidDropdown` — required: id, items, label, titleText; props: className, direction, disabled, initialSelectedItem, invalid, invalidText, isCondensed, itemToString, onChange, renderSelectedItem, selectedItem, warn, warnText, aria-label, autoAlign, decorator, downshiftProps, helperText, hideLabel, itemToElement, readOnly, size, type, translateWithId
- `FluidDropdownSkeleton`; props: className
- `FluidForm`
- `FluidMultiSelect` — required: id, items, label; props: className, clearSelectionDescription, clearSelectionText, direction, disabled, downshiftProps, initialSelectedItems, invalid, invalidText, isCondensed, itemToString, locale, onChange, onInputValueChange, onMenuChange, readOnly, selectedItems, selectionFeedback, titleText, useTitleInItem, warn, warnText, autoAlign, clearAnnouncement, decorator, helperText, hideLabel, itemToElement, open, size, type, compareItems, sortItems, translateWithId
- `FluidMultiSelectSkeleton`; props: className
- `FluidNumberInput` — required: id; props: allowEmpty, className, defaultValue, disableWheel, disabled, formatOptions, iconDescription, inputMode, invalid, invalidText, label, locale, max, min, onChange, onClick, onKeyUp, pattern, step, type, value, warn, warnText, readOnly, translateWithId
- `FluidNumberInputSkeleton`; props: className
- `FluidPasswordInput` — required: id, labelText; props: className, defaultValue, disabled, hidePasswordLabel, invalid, invalidText, isPassword, onChange, onClick, onTogglePasswordVisibility, placeholder, showPasswordLabel, value, warn, warnText, readOnly
- `FluidSearch` — required: labelText; props: autoComplete, className, closeButtonLabelText, defaultValue, disabled, id, onChange, onClear, onKeyDown, placeholder, role, type, value
- `FluidSearchSkeleton`; props: className
- `FluidSelect` — required: id; props: children, className, defaultValue, disabled, invalid, invalidText, labelText, onChange, warn, warnText, readOnly
- `FluidSelectSkeleton`; props: className
- `FluidTextArea` — required: labelText; props: className, cols, defaultValue, disabled, enableCounter, helperText, hideLabel, id, invalid, invalidText, light, maxCount, onChange, onClick, placeholder, rows, value, warn, warnText, readOnly, translateWithId
- `FluidTextAreaSkeleton`; props: className
- `FluidTextInput` — required: id, labelText; props: className, defaultValue, disabled, invalid, invalidText, isPassword, maxCount, enableCounter, onChange, onClick, placeholder, value, warn, warnText, readOnly, translateWithId
- `FluidTextInputSkeleton`; props: className
- `FluidTimePicker` — required: labelText, id; props: children, className, disabled, invalid, invalidText, warn, warnText, readOnly, defaultValue, isPassword, maxCount, enableCounter, onChange, onClick, placeholder, value, translateWithId
- `FluidTimePickerSelect` — required: id; props: children, className, defaultValue, disabled, labelText, onChange, readOnly
- `FluidTimePickerSkeleton` — required: className, isOnlyTwo
- `Form`
- `FormGroup` — required: children, legendText; props: className, disabled, invalid, legendId, message, messageText
- `FormItem`; props: children, className
- `FormLabel`; props: children, className, id
- `GlobalTheme`; props: theme, children
- `Grid`; props: align, children, className, condensed, fullWidth, narrow, withRowGap, as, ref
- `GridSettings` — required: mode; props: children, subgrid
- `Header`; props: children, aria-label, aria-labelledby, className
- `HeaderContainer` — required: render; props: isSideNavExpanded
- `HeaderGlobalAction` — required: children; props: id, aria-label, aria-labelledby, className, isActive, onClick, tooltipAlignment, tooltipDropShadow, tooltipHighContrast
- `HeaderGlobalBar`
- `HeaderMenu` — required: menuLinkName; props: aria-label, aria-labelledby, className, focusRef, isActive, onBlur, onClick, onKeyDown, renderMenuContent, tabIndex, children
- `HeaderMenuButton`; props: aria-label, aria-labelledby, className, renderMenuIcon, renderCloseIcon, isActive, isCollapsible
- `HeaderMenuItem` — required: children; props: className, isActive, isCurrentPage, aria-current, role, tabIndex, as, ref
- `HeaderName`; props: as, isSideNavExpanded, prefix
- `HeaderNavigation`
- `HeaderPanel`; props: addFocusListeners, children, className, expanded, href, onHeaderPanelFocus
- `HeaderSideNavItems`; props: className, children, hasDivider
- `Heading`
- `HStack`; props: as, children, className, gap, orientation
- `IdPrefix`; props: children, prefix
- `InlineCheckbox` — required: aria-label, id, name; props: ariaLabel, checked, disabled, indeterminate, onChange, onClick, onKeyDown, title
- `InlineLoading`; props: className, description, iconDescription, onSuccess, status, successDelay
- `InlineNotification`; props: aria-label, children, className, hideCloseButton, kind, lowContrast, onClose, onCloseButtonClick, role, statusIconDescription, subtitle, title
- `Layer`
- `Link`; props: aria-current, className, disabled, href, inline, renderIcon, size, target, visited, as, ref
- `ListItem`
- `Loading`; props: active, className, description, small, withOverlay
- `Menu` — required: label; props: backgroundToken, border, containerRef, children, className, menuAlignment, onClose, onOpen, open, size, target, x, y
- `MenuButton` — required: label; props: className, tabIndex, children, disabled, kind, size, menuAlignment, menuBackgroundToken, menuBorder, menuTarget
- `MenuItem` — required: label; props: children, className, dangerDescription, disabled, kind, onClick, renderIcon, shortcut
- `MenuItemDivider`; props: className
- `MenuItemGroup` — required: label; props: className, children
- `MenuItemRadioGroup` — required: label, items; props: className, onChange, itemToString, selectedItem, defaultSelectedItem
- `MenuItemSelectable` — required: label; props: defaultSelected, onChange, selected, className, children, onClick, dangerDescription, disabled, kind, renderIcon, shortcut
- `Modal`; props: alert, aria-label, children, className, closeButtonLabel, danger, dangerDescription, decorator, hasScrollingContent, id, isFullWidth, launcherButtonRef, loadingDescription, loadingIconDescription, loadingStatus, modalAriaLabel, modalHeading, modalLabel, onLoadingSuccess, onRequestClose, onRequestSubmit, onSecondarySubmit, open, passiveModal, preventCloseOnClickOutside, primaryButtonDisabled, primaryButtonText, secondaryButtonText, secondaryButtons, selectorPrimaryFocus, selectorsFloatingMenus, shouldSubmitOnEnter, size
- `ModalBody`; props: aria-label, aria-labelledby, children, hasForm, hasScrollingContent
- `ModalFooter` — required: children; props: className, closeModal, danger, dangerDescription, inputref, onRequestClose, onRequestSubmit, primaryButtonDisabled, primaryButtonText, primaryClassName, secondaryButtonText, secondaryButtons, secondaryClassName, loadingStatus, loadingDescription, loadingIconDescription, onLoadingSuccess
- `ModalHeader`; props: buttonOnClick, children, className, closeClassName, closeIconClassName, closeModal, iconDescription, label, labelClassName, title, titleClassName
- `ModalPresence` — required: open; props: _autoEnablePresence, _presenceId
- `ModalWrapper` — required: renderTriggerButtonIcon, triggerButtonKind; props: buttonTriggerClassName, buttonTriggerText, children, disabled, handleOpen, handleSubmit, id, modalBeforeContent, modalHeading, modalLabel, modalText, onKeyDown, passiveModal, preventCloseOnClickOutside, primaryButtonText, secondaryButtonText, selectorPrimaryFocus, shouldCloseAfterSubmit, status, triggerButtonIconDescription, withHeader
- `MultiSelect` — required: id, items, label; props: autoAlign, className, clearAnnouncement, clearSelectionDescription, clearSelectionText, decorator, direction, disabled, downshiftProps, helperText, hideLabel, initialSelectedItems, invalid, invalidText, itemToElement, itemToString, locale, onChange, onMenuChange, open, readOnly, selectedItems, selectionFeedback, size, titleText, type, useTitleInItem, warn, warnText, compareItems, sortItems, translateWithId
- `NotificationActionButton`; props: children, className, inline, onClick, badgeCount, dangerDescription, hasIconOnly, href, iconDescription, isExpressive, isSelected, kind, rel, renderIcon, size, target, tooltipAlignment, tooltipDropShadow, tooltipHighContrast, tooltipPosition, as, ref
- `NotificationButton`; props: aria-label, name, notificationType, renderIcon
- `NumberInput` — required: id; props: validate, allowEmpty, className, decorator, defaultValue, disableWheel, disabled, formatOptions, stepStartValue, helperText, hideLabel, hideSteppers, iconDescription, inputMode, invalid, invalidText, label, locale, max, min, onBlur, onStepperBlur, onChange, onClick, onKeyUp, pattern, readOnly, size, step, type, value, warn, warnText, translateWithId
- `NumberInputSkeleton`; props: className, hideLabel, size
- `OperationalTag`
- `OrderedList`; props: nested, native, isExpressive
- `OverflowMenu`; props: className, id, tabIndex, rel, aria-label, children, autoAlign, disabled, size, renderIcon
- `OverflowMenuItem`; props: className, title, dangerDescription, href, disabled, closeMenu, handleOverflowMenuItemFocus, hasDivider, index, itemText, isDelete, requireTitle, wrapperClassName
- `PageHeader`; props: onContentFullyCollapsed, onTitleClipped, onContentActionsClipped, fullWidthGrid, narrowGrid
- `PageHeader.BreadcrumbBar`; props: border, children, className, renderIcon, contentActions, contentActionsFlush, pageActions, pageActionsFlush, actionsAriaLabel
- `PageHeader.BreadcrumbOverflow`; props: renderOverflowBreadcrumb, aria-label, className, noTrailingSlash, size
- `PageHeader.BreadcrumbPageActions` — required: actions; props: className, overflowMenuLabel, buttonSize, buttonKind
- `PageHeader.Content` — required: title; props: children, className, renderIcon, titleAs, titleTruncate, contextualActions, pageActions
- `PageHeader.ContentPageActions`; props: children, className, menuButtonLabel, actions
- `PageHeader.ContentText`; props: children, className, subtitle, subtitleAs
- `PageHeader.HeroImage`; props: children, className, objectFit
- `PageHeader.Root`; props: onContentFullyCollapsed, onTitleClipped, onContentActionsClipped, fullWidthGrid, narrowGrid
- `PageHeader.ScrollButton`; props: collapseText, expandText, className, rel, children, dangerDescription, align, autoAlign, badgeCount, href, closeOnActivation, defaultOpen, disabled, dropShadow, enterDelayMs, highContrast, isSelected, kind, leaveDelayMs, size, target, wrapperClasses
- `PageHeader.TabBar`; props: children, className, disableStickyTabBar, tags, scroller
- `PageHeader.TagOverflow` — required: children; props: renderOverflowTag, renderPopoverContent
- `PageHeader.TitleBreadcrumb`; props: aria-current, className, href, isCurrentPage
- `PageHeaderBreadcrumbBar`; props: border, children, className, renderIcon, contentActions, contentActionsFlush, pageActions, pageActionsFlush, actionsAriaLabel
- `PageHeaderBreadcrumbOverflow`; props: renderOverflowBreadcrumb, aria-label, className, noTrailingSlash, size
- `PageHeaderBreadcrumbPageActions` — required: actions; props: className, overflowMenuLabel, buttonSize, buttonKind
- `PageHeaderContent` — required: title; props: children, className, renderIcon, titleAs, titleTruncate, contextualActions, pageActions
- `PageHeaderContentPageActions`; props: children, className, menuButtonLabel, actions
- `PageHeaderContentText`; props: children, className, subtitle, subtitleAs
- `PageHeaderHeroImage`; props: children, className, objectFit
- `PageHeaderScrollButton`; props: collapseText, expandText, className, rel, children, dangerDescription, align, autoAlign, badgeCount, href, closeOnActivation, defaultOpen, disabled, dropShadow, enterDelayMs, highContrast, isSelected, kind, leaveDelayMs, size, target, wrapperClasses
- `PageHeaderTabBar`; props: children, className, disableStickyTabBar, tags, scroller
- `PageHeaderTagOverflow` — required: children; props: renderOverflowTag, renderPopoverContent
- `PageHeaderTitleBreadcrumb`; props: aria-current, className, href, isCurrentPage
- `Pagination`; props: backwardText, backwardTextTooltipPosition, className, disabled, forwardText, forwardTextTooltipPosition, id, isLastPage, itemRangeText, itemText, itemsPerPageText, onChange, page, pageInputDisabled, pageNumberText, pageRangeText, pageSelectLabelText, renderPageSelect, pageSize, pageSizeInputDisabled, pageSizes, pageText, pagesUnknown, size, totalItems
- `PaginationNav`; props: className, disableOverflow, itemsShown, loop, onChange, page, size, tooltipAlignment, tooltipPosition, totalItems, translateWithId
- `PaginationSkeleton`; props: className
- `PasswordInput` — required: id, labelText; props: className, defaultValue, disabled, enableCounter, helperText, hideLabel, hidePasswordLabel, inline, invalid, invalidText, maxCount, onChange, onClick, onTogglePasswordVisibility, placeholder, readOnly, showPasswordLabel, size, tooltipAlignment, tooltipPosition, type, value, warn, warnText
- `Popover` — required: open; props: align, alignmentAxisOffset, backgroundToken, autoAlign, autoAlignBoundary, border, children, className, dropShadow, highContrast, isTabTip, onRequestClose, as, ref
- `PopoverContent`
- `PrimaryButton`; props: badgeCount, dangerDescription, hasIconOnly, href, iconDescription, isExpressive, isSelected, kind, rel, renderIcon, size, target, tooltipAlignment, tooltipDropShadow, tooltipHighContrast, tooltipPosition, as, ref
- `ProgressBar` — required: label; props: className, helperText, hideLabel, max, size, status, type, value
- `ProgressIndicator`; props: children, className, currentIndex, onChange, spaceEqually, vertical
- `ProgressIndicatorSkeleton`; props: className, vertical
- `ProgressStep` — required: label; props: className, complete, current, description, disabled, index, invalid, onClick, overflowTooltipProps, secondaryLabel, tooltipId, translateWithId
- `RadioButton` — required: labelText; props: checked, className, decorator, defaultChecked, disabled, hideLabel, id, labelPosition, name, onChange, onClick, value, required, invalid, invalidText, warn, warnText, readOnly
- `RadioButtonGroup` — required: name; props: children, className, decorator, defaultSelected, disabled, helperText, invalid, invalidText, labelPosition, legendText, onChange, orientation, readOnly, warn, warnText, valueSelected, required
- `RadioButtonSkeleton`; props: className
- `RadioTile` — required: value; props: checked, children, className, decorator, disabled, hasRoundedCorners, id, name, onChange, tabIndex, required
- `Row`; props: children, className, condensed, narrow, as
- `Search` — required: labelText; props: autoComplete, className, closeButtonLabelText, defaultValue, disabled, isExpanded, id, onChange, onClear, onExpand, placeholder, renderIcon, size, tooltipAlignment, type, value
- `SearchSkeleton`; props: className, size
- `SecondaryButton`; props: badgeCount, dangerDescription, hasIconOnly, href, iconDescription, isExpressive, isSelected, kind, rel, renderIcon, size, target, tooltipAlignment, tooltipDropShadow, tooltipHighContrast, tooltipPosition, as, ref
- `Section`
- `Select` — required: id; props: defaultValue, className, children, onChange, disabled, size, readOnly, inline, decorator, helperText, invalid, invalidText, warn, warnText, hideLabel, labelText, noLabel
- `SelectableTag`
- `SelectableTile`; props: children, className, decorator, disabled, hasRoundedCorners, id, onChange, onClick, onKeyDown, selected, tabIndex, title
- `SelectItem` — required: text, value; props: className, disabled, hidden
- `SelectItemGroup` — required: label; props: children, className, disabled
- `SelectSkeleton`; props: className, hideLabel
- `SideNav`; props: onToggle, href, enterDelayMs, expanded, defaultExpanded, isChildOfHeader, isFixedNav, isRail, isPersistent, addFocusListeners, addMouseListeners, onOverlayClick, onSideNavBlur
- `SideNavDetails` — required: title; props: children, className
- `SideNavDivider`; props: className
- `SideNavFooter` — required: assistiveText, expanded, onToggle; props: className
- `SideNavHeader` — required: renderIcon; props: children, className, isSideNavExpanded
- `SideNavIcon` — required: children; props: className, small
- `SideNavItem` — required: children; props: className, large
- `SideNavItems` — required: children; props: className, isSideNavExpanded
- `SideNavLink` — required: children; props: as, isSideNavExpanded, aria-label, aria-labelledby, className, isActive, large, renderIcon, tabIndex
- `SideNavLinkText` — required: children; props: className
- `SideNavMenu` — required: title; props: className, children, defaultExpanded, isActive, large, renderIcon, isSideNavExpanded, tabIndex
- `SideNavMenuItem`; props: as, isSideNavExpanded, children, className, isActive, href
- `SideNavSwitcher` — required: labelText, options; props: className, onChange
- `SkeletonIcon`; props: className
- `SkeletonPlaceholder`; props: className
- `SkeletonText`; props: className, heading, lineCount, paragraph, width
- `SkipToContent`; props: children
- `Slider` — required: max, min, value; props: ariaLabelInput, unstable_ariaLabelInputUpper, children, className, disabled, formatLabel, hideTextInput, id, inputType, invalid, invalidText, labelText, hideLabel, maxLabel, minLabel, name, unstable_nameUpper, onBlur, onChange, onInputKeyUp, onRelease, readOnly, required, step, stepMultiplier, unstable_valueUpper, warn, warnText, translateWithId
- `SliderSkeleton`; props: ariaLabel, unstable_ariaLabelHandleUpper, className, hideLabel, twoHandles
- `Stack`; props: as, children, className, gap, orientation
- `StackProvider` — required: children; props: stackStepSize
- `StaticNotification`; props: actionButtonLabel, children, className, kind, lowContrast, onActionButtonClick, statusIconDescription, subtitle, title, titleId
- `StructuredListBody`; props: children, className, head, onKeyDown
- `StructuredListCell`; props: children, className, head, noWrap
- `StructuredListHead`
- `StructuredListInput`; props: className, id, name, onChange, title
- `StructuredListRow`; props: children, className, head, onClick, onKeyDown, selection, id
- `StructuredListSkeleton`; props: className, rowCount
- `StructuredListWrapper`; props: aria-label, children, className, isCondensed, isFlush, selection, selectedInitialRow
- `Switch`; props: children, className, disabled, index, name, onClick, onKeyDown, selected, text
- `Switcher` — required: children; props: aria-label, aria-labelledby, className, expanded
- `SwitcherDivider`; props: className
- `SwitcherItem` — required: children; props: aria-label, aria-labelledby, className, handleSwitcherItemFocus, index, onKeyDown, onClick, tabIndex, expanded, isSelected, href, target, rel
- `Tab`; props: as, children, className, disabled, onClick, onKeyDown, renderButton, renderIcon, secondaryLabel
- `TabContent`
- `Table`; props: experimentalAutoAlign, className, isSortable, overflowMenuOnHover, size, stickyHeader, useStaticWidth, useZebraStyles, tabIndex
- `TableActionList`
- `TableBatchAction`; props: hasIconOnly, iconDescription, renderIcon
- `TableBatchActions` — required: onCancel, totalSelected; props: children, onSelectAll, shouldShowBatchActions, totalCount, translateWithId
- `TableBody`; props: aria-live
- `TableCell`; props: children, className, colSpan, hasAILabelHeader, headers
- `TableContainer`; props: aiEnabled, decorator, description, stickyHeader, useStaticWidth, title
- `TableDecoratorRow`; props: className, decorator
- `TableExpandedRow` — required: colSpan
- `TableExpandHeader`; props: aria-controls, aria-label, enableToggle, expandIconDescription, isExpanded, onExpand
- `TableExpandRow` — required: aria-label, onExpand; props: aria-controls, expandHeader, expandIconDescription, isExpanded, isSelected
- `TableHead`
- `TableHeader`; props: children, className, colSpan, id, isSortHeader, isSortable, onClick, scope, decorator, sortDirection, translateWithId
- `TableRow`; props: className, isExpanded, onExpand, isSelected, expandHeader
- `TableSelectAll` — required: id, name, onSelect; props: aria-label, checked, className, disabled, indeterminate
- `TableSelectRow` — required: id, name, onSelect; props: aria-label, checked, className, disabled, onChange, radio
- `TableSlugRow`; props: className, slug
- `TableToolbar`; props: aria-label, children, size
- `TableToolbarAction` — required: onClick; props: children, closeMenu
- `TableToolbarContent`
- `TableToolbarMenu` — required: children; props: aria-label, className, direction, flipped, iconClass, id, iconDescription, light, menuOffset, menuOffsetFlip, menuOptionsClass, onClick, onClose, onOpen, open, renderIcon, selectorPrimaryFocus, size, rel, dangerDescription, align, autoAlign, badgeCount, href, closeOnActivation, defaultOpen, disabled, dropShadow, enterDelayMs, highContrast, isSelected, leaveDelayMs, target, wrapperClasses
- `TableToolbarSearch`; props: defaultExpanded, defaultValue, expanded, labelText, onBlur, onChange, onExpand, onFocus, persistent, searchContainerClass, tabIndex, className, id, disabled, size, type, value, autoComplete, placeholder, renderIcon, tooltipAlignment, isExpanded, closeButtonLabelText, onClear, translateWithId
- `TabList`; props: activation, aria-label, children, className, contained, fullWidth, iconSize, leftOverflowButtonProps, light, rightOverflowButtonProps, scrollDebounceWait, scrollIntoView, size
- `TabListVertical`; props: activation, aria-label, children, className, scrollIntoView, size
- `TabPanel`; props: children, className
- `TabPanels`; props: children
- `Tabs`; props: children, defaultSelectedIndex, dismissable, onChange, onTabCloseRequest, selectedIndex
- `TabsSkeleton`; props: className, contained
- `TabsVertical`; props: children, defaultSelectedIndex, height, onChange, selectedIndex
- `Tag`; props: className, disabled, id, renderIcon, size, text
- `TagSkeleton`; props: className, size
- `Tearsheet`; props: children, open, className, containerClassName, verticalGap, influencerWidth, summaryContentWidth, variant, decorator, selectorsFloatingMenus, ariaLabel, onClose, selectorPrimaryFocus, portalTarget, disablePortal, keepMounted, aria-label, aria-labelledby, aria-describedby, danger, isFullWidth, launcherButtonRef, onKeyDown, preventCloseOnClickOutside, size
- `Tearsheet.Body`; props: children, className
- `Tearsheet.Footer`; props: children, className, actions, buttonSize
- `Tearsheet.Header`; props: children, closeIconDescription, hideCloseButton, className, disableHeaderCollapse, onHeaderCollapse
- `Tearsheet.HeaderActionItem` — required: children; props: className, overflowItemLabel, id
- `Tearsheet.HeaderActions` — required: children; props: className, menuButtonProps
- `Tearsheet.HeaderContent` — required: title; props: children, label, description, titleStart, titleEnd, headerActions
- `Tearsheet.Influencer` — required: children; props: className, influencerPanelOpen, onInfluencerPanelClose, isFlush, influencerPanelTriggerRef, influencerPanelAriaLabel
- `Tearsheet.MainContent` — required: children; props: className, isFlush
- `Tearsheet.NavigationBar` — required: children; props: scroller, className
- `Tearsheet.ScrollButton`; props: collapseText, expandText, className, rel, dangerDescription, align, autoAlign, badgeCount, href, closeOnActivation, defaultOpen, disabled, dropShadow, enterDelayMs, highContrast, isSelected, kind, leaveDelayMs, size, target, wrapperClasses
- `Tearsheet.SummaryContent` — required: children; props: className, summaryPanelOpen, onSummaryPanelClose, isFlush, summaryPanelTriggerRef, summaryPanelAriaLabel
- `TextArea` — required: labelText; props: className, cols, decorator, defaultValue, disabled, enableCounter, helperText, hideLabel, id, invalid, invalidText, maxCount, onChange, onClick, onKeyDown, placeholder, readOnly, rows, value, warn, warnText, counterMode, translateWithId
- `TextAreaSkeleton`; props: className, hideLabel
- `TextInput` — required: id, labelText; props: className, decorator, defaultValue, disabled, enableCounter, helperText, hideLabel, inline, invalid, invalidText, light, maxCount, onChange, onClick, placeholder, readOnly, size, type, value, warn, warnText, translateWithId
- `TextInputSkeleton`; props: className, hideLabel, size
- `Theme`; props: theme, children, className, as
- `Tile`; props: children, className, decorator, hasRoundedCorners
- `TileAboveTheFoldContent`; props: children
- `TileBelowTheFoldContent`; props: children
- `TileGroup` — required: name; props: children, className, defaultSelected, disabled, legend, onChange, valueSelected, required
- `TimePicker` — required: id; props: children, className, inputClassName, pickerClassName, disabled, hideLabel, invalid, invalidText, warning, warningText, labelText, maxLength, onBlur, onChange, onClick, pattern, placeholder, readOnly, size, type, value
- `TimePickerSelect` — required: id; props: children, className, defaultValue, disabled
- `ToastNotification`; props: aria-label, caption, children, className, hideCloseButton, kind, lowContrast, onClose, onCloseButtonClick, role, statusIconDescription, subtitle, timeout, title
- `Toggle` — required: id; props: aria-labelledby, labelA, labelB, labelText, hideLabel, onClick, onToggle, size, readOnly, defaultToggled, toggled
- `ToggleSkeleton`; props: aria-label, className
- `ToggleSmallSkeleton` — required: aria-label; props: className, id, labelText
- `Toggletip`; props: defaultOpen, className, children, align, autoAlign, dropShadow, highContrast, alignmentAxisOffset, backgroundToken, autoAlignBoundary, border, isTabTip, onRequestClose, as, ref
- `ToggletipActions`; props: children, className
- `ToggletipButton`
- `ToggletipContent`; props: children, className
- `ToggletipLabel`; props: as, children, className
- `Tooltip`; props: align, children, className, closeOnActivation, defaultOpen, description, dropShadow, enterDelayMs, highContrast, label, leaveDelayMs, as, ref
- `TreeNode` — required: label; props: children, className, defaultIsExpanded, disabled, id, isExpanded, onSelect, onToggle, renderIcon, value, href, align, autoAlign
- `TreeView` — required: label; props: active, children, className, hideLabel, multiselect, onActivate, onSelect, selected, size
- `TreeView.TreeNode` — required: label; props: children, className, defaultIsExpanded, disabled, id, isExpanded, onSelect, onToggle, renderIcon, value, href, align, autoAlign
- `UnorderedList`; props: nested, isExpressive
- `VStack`; props: as, children, className, gap, orientation
