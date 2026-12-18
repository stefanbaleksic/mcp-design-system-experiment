---
version: alpha
name: "Helsinki Design System 6.0.9"
description: "Tokens and React components of hds-react 6.0.9, generated from the package."
omitted:
  - section: rounded
    reason: "Not published as tokens by the package"
  - section: motion
    reason: "Not included in this experiment"
---

# Helsinki Design System

## Overview

Build the user interface with the React components of `hds-react` 6.0.9. Import them from `hds-react`. Use the design tokens below for colours, spacing and type instead of hard-coded values. Use a component of the system when one exists for the element.

## Colors

Each colour token is a CSS custom property of the system. Use it as `var(--<name>)` (for example `var(--color-bus)`). `primary` is `--color-bus`.

```yaml
colors:
  primary: "#0000bf"
  color-alert: "#ffda07"
  color-alert-dark: "#c27900"
  color-alert-light: "#fff4b4"
  color-black: "#000000"
  color-black-10: "#e6e6e6"
  color-black-20: "#cccccc"
  color-black-30: "#b3b3b3"
  color-black-40: "#999999"
  color-black-5: "#f2f2f2"
  color-black-50: "#808080"
  color-black-60: "#595959"
  color-black-70: "#4d4d4d"
  color-black-80: "#333333"
  color-black-90: "#1a1a1a"
  color-brick: "#bd2719"
  color-brick-dark: "#800e04"
  color-brick-light: "#ffeeed"
  color-brick-medium-light: "#facbc8"
  color-bus: "#0000bf"
  color-bus-dark: "#00005e"
  color-bus-light: "#f0f0ff"
  color-bus-medium-light: "#ccccff"
  color-coat-of-arms: "#0072c6"
  color-coat-of-arms-dark: "#005799"
  color-coat-of-arms-light: "#e6f4ff"
  color-coat-of-arms-medium-light: "#b5daf7"
  color-copper: "#00d7a7"
  color-copper-dark: "#00a17d"
  color-copper-light: "#cffaf1"
  color-copper-medium-light: "#9ef0de"
  color-engel: "#ffe977"
  color-engel-dark: "#dbc030"
  color-engel-light: "#fff9db"
  color-engel-medium-light: "#fff3b8"
  color-error: "#b01038"
  color-error-dark: "#8d0d2d"
  color-error-light: "#f6e2e6"
  color-focus-outline: "#0072c6"
  color-fog: "#9fc9eb"
  color-fog-dark: "#72a5cf"
  color-fog-light: "#e8f3fc"
  color-fog-medium-light: "#d0e6f7"
  color-gold: "#c2a251"
  color-gold-dark: "#9e823c"
  color-gold-light: "#f7f2e4"
  color-gold-medium-light: "#e8d7a7"
  color-info: "#0062b9"
  color-info-dark: "#004f94"
  color-info-light: "#e5eff8"
  color-metro: "#fd4f00"
  color-metro-dark: "#bd2f00"
  color-metro-light: "#ffeee6"
  color-metro-medium-light: "#ffcab3"
  color-silver: "#dedfe1"
  color-silver-dark: "#b0b8bf"
  color-silver-light: "#f7f7f8"
  color-silver-medium-light: "#efeff0"
  color-success: "#007a64"
  color-success-dark: "#006250"
  color-success-light: "#e2f5f3"
  color-summer: "#ffc61e"
  color-summer-dark: "#cc9200"
  color-summer-light: "#fff4d4"
  color-summer-medium-light: "#ffe49c"
  color-suomenlinna: "#f5a3c7"
  color-suomenlinna-dark: "#e673a5"
  color-suomenlinna-light: "#fff0f7"
  color-suomenlinna-medium-light: "#ffdbeb"
  color-tram: "#008741"
  color-tram-dark: "#006631"
  color-tram-light: "#dff7eb"
  color-tram-medium-light: "#a3e3c2"
  color-white: "#ffffff"
```

## Typography

Font sizes are CSS custom properties `--fontsize-<name>`; line heights are `--lineheight-s|m|l|xl`.

```yaml
typography:
  body-l:
    fontSize: "1.125rem"
    fontFamily: "HelsinkiGroteskPro"
  body-m:
    fontSize: "1rem"
    fontFamily: "HelsinkiGroteskPro"
  body-s:
    fontSize: "0.875rem"
    fontFamily: "HelsinkiGroteskPro"
  body-xl:
    fontSize: "1.25rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-l:
    fontSize: "2rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-m:
    fontSize: "1.5rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-s:
    fontSize: "1.25rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-xl:
    fontSize: "3rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-xl-mobile:
    fontSize: "2.5rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-xs:
    fontSize: "1.125rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-xxl:
    fontSize: "4rem"
    fontFamily: "HelsinkiGroteskPro"
  heading-xxs:
    fontSize: "1rem"
    fontFamily: "HelsinkiGroteskPro"
```

## Layout

Spacing tokens are CSS custom properties `--spacing-<name>`; container widths are `--container-width-<name>`.

```yaml
spacing:
  container-width-l: "944px"
  container-width-m: "720px"
  container-width-s: "544px"
  container-width-xl: "1200px"
  container-width-xs: "288px"
  spacing-2-xl: "3.0rem"
  spacing-2-xs: "0.5rem"
  spacing-3-xl: "3.5rem"
  spacing-3-xs: "0.25rem"
  spacing-4-xl: "4rem"
  spacing-4-xs: "0.125rem"
  spacing-5-xl: "4.5rem"
  spacing-l: "2rem"
  spacing-layout-2-xl: "8rem"
  spacing-layout-2-xs: "1rem"
  spacing-layout-l: "4rem"
  spacing-layout-m: "3rem"
  spacing-layout-s: "2rem"
  spacing-layout-xl: "6rem"
  spacing-layout-xs: "1.5rem"
  spacing-m: "1.5rem"
  spacing-s: "1rem"
  spacing-xl: "2.5rem"
  spacing-xs: "0.75rem"
```

## Elevation & Depth

- `--box-shadow-l`: `0px 2px 20px 0px rgba(0, 0, 0, 0.2)`
- `--box-shadow-m`: `0px 2px 10px 0px rgba(0, 0, 0, 0.1)`
- `--box-shadow-s`: `0px 2px 10px 0px rgba(0, 0, 0, 0.07)`

## Components

90 components. Import: `import { Name } from 'hds-react';`. Compound components (`Parent.Child`) are used as members of the parent. For each component: required props first, then the other own props. HTML attributes are accepted and not listed.

- `Accordion`; props: style, className, border, card, closeButton, closeButtonClassName, heading, headingLevel, initiallyOpen, language, size, theme
- `Breadcrumb` — required: aria-label, list; props: theme
- `Button` — required: children; props: className, size, theme, fullWidth, iconStart, iconEnd, variant
- `Card`; props: className, children, boxShadow, border, heading, headingAriaLevel, text, theme
- `Checkbox` — required: id; props: className, errorText, helperText, indeterminate, label, style, tooltip
- `Columns`
- `Container`; props: alignWithHeader
- `CookieConsentContextProvider` — required: children; props: siteSettings, options, onChange, settingsPageId
- `DateInput` — required: id; props: label, style, ref, defaultValue, className, children, onBlur, type, value, placeholder, required, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, labelId, successText, infoText, clearButtonAriaLabel, clearButton, onButtonClick, buttonIcon, buttonAriaLabel, buttonAriaControlsId, buttonAriaExpanded, closeButtonLabel, disableConfirmation, disableDatePicker, initialMonth, language, onChange, openButtonAriaLabel, selectButtonLabel, minDate, maxDate, isDateDisabledBy, setDateClassName, legend, setDateAriaDescribedBy, dateFormat, malformedDateErrorText, dateOutsideRangeErrorText
- `Dialog` — required: id, aria-labelledby, isOpen; props: style, className, aria-describedby, boxShadow, focusAfterCloseRef, focusAfterCloseElement, scrollable, variant, theme, targetElement, close, closeButtonLabelText
- `Dialog.ActionButtons`; props: className
- `Dialog.Content`; props: id
- `Dialog.Header` — required: id, title; props: iconStart
- `Fieldset` — required: heading; props: className, border, helperText, tooltip
- `FileInput` — required: label, id, onChange; props: style, ref, className, children, onBlur, required, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, labelId, successText, infoText, accept, buttonLabel, defaultValue, disabled, dragAndDrop, dragAndDropLabel, dragAndDropInputLabel, language, minSize, maxSize, multiple
- `Footer`; props: className, footerProps, korosType, theme, title
- `Footer.Base` — required: logo; props: role, backToTopLabel, copyrightHolder, copyrightText, logoHref, onBackToTopClick, onLogoClick, showBackToTopButton, year
- `Footer.Custom`; props: className, id, role
- `Footer.GroupHeading`; props: as, href, id, label
- `Footer.Link`; props: as, external, icon, label, openInNewTab, openInNewTabAriaLabel, openInExternalDomainAriaLabel
- `Footer.Navigation`; props: role
- `Footer.NavigationGroup` — required: headingLink; props: className, id
- `Footer.Utilities` — required: children; props: role, soMeLinks, soMeSectionProps
- `Footer.UtilityGroup`; props: className, id, children, crossOrigin, onPointerEnterCapture, onPointerLeaveCapture, headingLink
- `Header`; props: className, id, theme, defaultLanguage, onDidChangeLanguage, languages
- `Header.ActionBar` — required: title, frontPageLabel, logo, titleHref; props: className, role, logoAriaLabel, logoHref, menuButtonLabel, menuButtonAriaLabel, onLogoClick, onMenuClick, onTitleClick, openFrontPageLinksAriaLabel, titleAriaLabel, titleStyle
- `Header.ActionBarButton`; props: label, ref, fullWidth, icon, fixedRightPosition
- `Header.ActionBarItem` — required: id; props: avatar, closeIcon, closeLabel, dropdownClassName, fixedRightPosition, fullWidth, fullWidthDropdown, icon, iconClassName, label, labelOnRight, preventButtonResize, listRole
- `Header.ActionBarSubItem`; props: ref, iconStart, iconEnd, notificationBubbleContent, notificationBubbleAriaLabel, label, isHeading, bold, selected, href, external, openInExternalDomainAriaLabel
- `Header.ActionBarSubItemGroup`; props: ref, iconStart, iconEnd, notificationBubbleContent, notificationBubbleAriaLabel, label, isHeading, bold, selected, href, external, openInExternalDomainAriaLabel
- `Header.LanguageButton` — required: label, value; props: isPrimary
- `Header.LanguageSelector`; props: languageHeading, sortLanguageOptions, id, avatar, closeIcon, closeLabel, dropdownClassName, fixedRightPosition, fullWidth, fullWidthDropdown, icon, iconClassName, label, labelOnRight, preventButtonResize, listRole
- `Header.Link` — required: label; props: active, as, className, closeDropdownAriaButtonLabel, dropdownButtonClassName, dropdownClassName, dropdownLinkClassName, dropdownLinks, href, onDropdownButtonClick, openDropdownAriaButtonLabel, wrapperClassName
- `Header.LoginButton` — required: errorLabel, errorText, errorCloseAriaLabel, loggingInText, id; props: spinnerColor, errorPosition, redirectionProps, redirectWithLanguage, onClick, activeStateIcon, activeStateLabel, avatar, fixedRightPosition, fullWidth, hasSubItems, icon, isActive, label, ref, preventButtonResize
- `Header.LogoutSubmenuButton` — required: errorLabel, errorText, errorCloseAriaLabel, loggingOutText, id; props: spinnerColor, errorPosition, redirectionProps, redirectWithLanguage, onClick, activeStateIcon, activeStateLabel, avatar, fixedRightPosition, fullWidth, hasSubItems, icon, isActive, label, ref, preventButtonResize
- `Header.NavigationMenu`; props: id, children
- `Header.Search`; props: label, fullWidth, icon, avatar, preventButtonResize, fixedRightPosition, dropdownClassName, closeIcon, closeLabel, fullWidthDropdown, iconClassName, labelOnRight, listRole, id, onSubmit, onSearch, texts, buttonIcon
- `Header.SimpleLanguageOptions` — required: languages
- `Header.SkipLink` — required: label, skipTo; props: theme
- `Header.UniversalBar`; props: className, id, role, children, primaryLinkHref, primaryLinkText
- `Header.UserMenuButton` — required: id; props: avatar, closeIcon, closeLabel, dropdownClassName, fixedRightPosition, fullWidth, fullWidthDropdown, icon, iconClassName, label, labelOnRight, preventButtonResize, listRole
- `Hero`; props: showArrowIcon, centeredContent, imageSrc, information, koros, theme, variant
- `Hero.Text`
- `Hero.Title`; props: headingLevel
- `Highlight` — required: text; props: theme, size, type, reference
- `ImageWithCard` — required: src; props: className, color, fullWidth, cardAlignment, cardLayout
- `Koros`; props: style, className, dense, flipVertical, rotate, type
- `Link` — required: children, href; props: disableVisitedStyles, external, iconStart, iconEnd, openInNewTab, openInNewTabLabel, openInExternalDomainAriaLabel, size, style, useButtonStyles
- `Linkbox` — required: linkAriaLabel, linkboxAriaLabel; props: external, heading, headingAriaLevel, imgProps, noBackground, openInExternalDomainAriaLabel, openInNewTab, openInNewTabLabel, text, border, size
- `LoadingSpinner`; props: className, multicolor, small, theme, loadingText, loadingFinishedText, valuenow
- `LoginButton` — required: errorText, loggingInText, children; props: spinnerColor, redirectionProps, onClick, className, size, theme, fullWidth, iconStart, iconEnd, variant
- `LoginCallbackHandler` — required: children, onSuccess, onError
- `LoginProvider` — required: userManagerSettings; props: apiTokensClientSettings, sessionPollerSettings, debug, modules
- `Logo` — required: src; props: style, title, className, aria-hidden, alt, size
- `ModularOptionList`; props: children, disabled, groups, id, invalid, multiSelect, onBlur, onChange, onFocus, options, texts, theme, value, virtualize, visibleOptions, ref
- `Notification`; props: style, className, ref, autoClose, autoCloseDuration, boxShadow, closeAnimationDuration, displayAutoCloseProgress, invisible, label, link, notificationAriaLabel, onClose, type, headingLevel, autofocus, position, size, dismissible, closeButtonLabelText
- `NumberInput` — required: id, label; props: style, ref, className, onBlur, onChange, type, max, min, required, step, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, labelId, successText, infoText, clearButtonAriaLabel, clearButton, buttonAriaControlsId, buttonAriaExpanded, defaultValue, minusStepButtonAriaLabel, plusStepButtonAriaLabel, unit, value
- `Pagination` — required: pageCount, pageHref, pageIndex, paginationAriaLabel; props: hideNextButton, hidePrevButton, language, onChange, siblingCount, theme
- `PasswordInput` — required: id, label; props: style, ref, defaultValue, className, onBlur, onChange, value, placeholder, required, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, labelId, successText, infoText, clearButtonAriaLabel, clearButton, buttonAriaControlsId, buttonAriaExpanded, includeShowPasswordButton, initiallyRevealed, revealPasswordButtonAriaLabel, concealPasswordButtonAriaLabel, type
- `PhoneInput` — required: id; props: label, style, ref, defaultValue, className, onBlur, onChange, type, value, placeholder, required, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, labelId, successText, infoText, clearButtonAriaLabel, clearButton, buttonAriaControlsId, buttonAriaExpanded
- `RadioButton` — required: id; props: className, helperText, label, style, value
- `Search`; props: id, children, onFocus, onBlur, theme, disabled, placeholder, required, tooltip, options, invalid, visibleOptions, virtualize, groups, texts, clearable, icon, onClose, onSearch, open, onSend, hideSubmitButton, onChange, value, ref, historyId
- `Section`; props: className, color, korosType
- `Select`; props: children, clearable, disabled, filter, groups, icon, id, invalid, multiSelect, noTags, onBlur, onClose, onChange, onFocus, onSearch, open, options, required, texts, theme, tooltip, value, virtualize, visibleOptions, ref
- `SelectionGroup`; props: className, label, direction, errorText, helperText, required, tooltip
- `SessionEndedHandler` — required: content; props: ids, dialogProps
- `SideNavigation` — required: id, toggleButtonLabel; props: style, className, defaultOpenMainLevels, theme
- `SideNavigation.MainLevel` — required: id, label; props: href, icon, index, withDivider, className, style, children, onClick, active, external, openInNewTab, openInNewTabLabel, openInExternalDomainAriaLabel
- `SideNavigation.SkipLink` — required: label, skipTo; props: theme
- `SideNavigation.SubLevel` — required: id, href, label; props: active, mainLevelIndex, className, style
- `StatusLabel`; props: className, type, iconStart
- `StepByStep` — required: steps; props: title, className, headerClassName, headerLevel, helpText, numberedList
- `Stepper` — required: steps; props: className, headingClassName, language, onStepClick, renderCustomStateAriaLabel, renderCustomStepCountLabel, renderCustomStepHeading, selectedStep, small, stepHeading, stepHeadingAriaLevel, theme
- `Tab`; props: onClick, className, style, index
- `Table` — required: cols, indexKey, rows; props: id, ariaLabelCheckboxSelection, ariaLabelSortButtonAscending, ariaLabelSortButtonDescending, ariaLabelSortButtonUnset, caption, checkboxSelection, clearSelectionsText, customActionButtons, dense, heading, headingAriaLevel, headingClassName, headingId, initialSortingColumnKey, initialSortingOrder, onSort, renderIndexCol, selectAllRowsText, selectedRows, setSelectedRows, textAlignContentRight, theme, variant, verticalHeaders, verticalLines, withoutOuterBorder, zebra
- `TabList`; props: className, style
- `TabPanel`; props: className, style, index
- `Tabs`; props: initiallyActiveTab, small, theme
- `Tabs.Tab`; props: onClick, className, style, index
- `Tabs.TabList`; props: className, style
- `Tabs.TabPanel`; props: className, style, index
- `Tag` — required: children; props: className, iconStart, iconEnd, multiline, size, theme, onClick, ref, href, target, onDelete
- `TextArea`; props: label, ref, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, labelId, successText, infoText, placeholder, value, defaultValue, style
- `TextInput` — required: id; props: label, style, className, children, onBlur, required, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, successText, infoText, clearButtonAriaLabel, clearButton, defaultValue, labelId, onChange, onButtonClick, placeholder, type, value, ref, buttonIcon, buttonAriaLabel, buttonAriaControlsId, buttonAriaExpanded
- `TimeInput` — required: id, hoursLabel, minutesLabel; props: label, style, ref, defaultValue, className, onBlur, onChange, type, value, placeholder, required, errorText, helperText, tooltip, hideLabel, invalid, isAriaLabelledBy, labelId, successText, infoText, clearButtonAriaLabel, clearButton, buttonAriaControlsId, buttonAriaExpanded
- `ToggleButton` — required: id, onChange, label, checked; props: disabled, tooltip, variant, theme
- `Tooltip`; props: className, boxShadow, placement, small, buttonLabel, tooltipLabel, buttonClassName, tooltipClassName
- `WithAuthenticatedUser`; props: children
- `WithAuthentication`; props: AuthorisedComponent, UnauthorisedComponent
- `WithoutAuthenticatedUser`
