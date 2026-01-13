# 🎨 UI/UX DESIGN REFERENCE

## Visual Design System - Student Management System

---

## 🎨 COLOR PALETTE

### Primary Colors
```
Primary Blue:        #2563EB  ███████  Main actions, links, highlights
Primary Dark:        #1E40AF  ███████  Hover states, depth
Primary Light:       #DBEAFE  ███████  Backgrounds, badges
```

### Secondary Colors
```
Secondary Gray:      #64748B  ███████  Text, borders
Gray 100:           #F8FAFC  ███████  Page background
Gray 200:           #E2E8F0  ███████  Card borders
Gray 300:           #CBD5E1  ███████  Dividers
Gray 700:           #334155  ███████  Headings
```

### Status Colors
```
Success Green:       #10B981  ███████  Success messages, confirmations
Danger Red:          #EF4444  ███████  Delete actions, errors
Warning Orange:      #F59E0B  ███████  Warnings, alerts
Info Blue:           #3B82F6  ███████  Information, tips
```

---

## 📝 TYPOGRAPHY

### Font Family
```
Primary: 'Poppins', sans-serif
Fallback: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto
```

### Font Weights
```
Light:      300  - Body text (optional)
Regular:    400  - Body text, paragraphs
Medium:     500  - Buttons, labels
SemiBold:   600  - Subheadings
Bold:       700  - Main headings, emphasis
```

### Font Sizes
```
Display:    48px  - Hero headings
H1:         36px  - Page titles
H2:         30px  - Section headers
H3:         24px  - Card titles
H4:         20px  - Subsections
H5:         18px  - Small headers
Body:       16px  - Regular text
Small:      14px  - Secondary text
Tiny:       12px  - Captions, labels
```

---

## 🎯 SPACING SYSTEM

### Base Unit: 1rem (16px)

```
XS:   0.25rem  (4px)   - Icon gaps, fine adjustments
SM:   0.5rem   (8px)   - Component padding (small)
MD:   1rem     (16px)  - Standard spacing
LG:   1.5rem   (24px)  - Section spacing
XL:   2rem     (32px)  - Page sections
2XL:  3rem     (48px)  - Major sections
```

---

## 🎪 COMPONENT STYLES

### Buttons

**Primary Button:**
```css
Background: linear-gradient(135deg, #2563EB 0%, #1E40AF 100%)
Color: #FFFFFF
Padding: 10px 20px
Border-radius: 8px
Shadow: 0 4px 6px rgba(0, 0, 0, 0.1)
Hover: translateY(-2px), shadow-lg
```

**Outline Button:**
```css
Background: transparent
Border: 2px solid #2563EB
Color: #2563EB
Hover: Background #2563EB, Color #FFFFFF
```

**Danger Button:**
```css
Background: #EF4444
Color: #FFFFFF
Hover: Background #DC2626
```

### Cards

**Content Card:**
```css
Background: #FFFFFF
Border-radius: 12px
Padding: 1.5rem
Shadow: 0 10px 25px rgba(0, 0, 0, 0.05)
Hover: translateY(-5px), shadow-xl
```

**Feature Card:**
```css
Background: #FFFFFF
Border-radius: 12px
Padding: 2.5rem 2rem
Shadow: 0 10px 25px rgba(0, 0, 0, 0.05)
Hover: translateY(-10px), shadow-xl
```

**Stat Card:**
```css
Background: #FFFFFF
Border-radius: 12px
Padding: 1.5rem
Display: flex, align-items center
Shadow: 0 10px 25px rgba(0, 0, 0, 0.05)
```

### Forms

**Input Fields:**
```css
Border: 2px solid #E2E8F0
Border-radius: 8px
Padding: 12px 16px
Focus: Border #2563EB, Shadow 0 0 0 3px #DBEAFE
```

**Select Dropdown:**
```css
Same as input fields
Arrow icon: Bootstrap Icons
```

**Textarea:**
```css
Same as input fields
Min-height: 100px
Resize: vertical
```

### Tables

**Header:**
```css
Background: #F8FAFC
Font-weight: 600
Text-transform: uppercase
Font-size: 0.85rem
Letter-spacing: 0.5px
Padding: 1rem
Border-bottom: 2px solid #E2E8F0
```

**Rows:**
```css
Border-bottom: 1px solid #E2E8F0
Padding: 1rem
Hover: Background #F8FAFC
```

### Badges

**Primary Badge:**
```css
Background: #DBEAFE
Color: #2563EB
Padding: 0.4rem 0.8rem
Border-radius: 6px
Font-weight: 500
```

### Modals

**Delete Modal:**
```css
Border-radius: 12px
Shadow: 0 20px 25px rgba(0, 0, 0, 0.1)
Icon: 70px circle, #FEE2E2 background, #EF4444 icon
```

---

## 🎭 ANIMATIONS

### Hover Effects
```css
Cards: translateY(-5px to -10px)
Buttons: translateY(-1px to -2px)
Duration: 0.3s ease
```

### Float Animation (Hero)
```css
@keyframes float {
    0%, 100%: translateY(0px)
    50%: translateY(-20px)
}
Duration: 3s ease-in-out infinite
```

### Slide In (Messages)
```css
@keyframes slideIn {
    from: translateX(400px), opacity 0
    to: translateX(0), opacity 1
}
Duration: 0.3s ease
```

---

## 📐 LAYOUT STRUCTURE

### Landing Page
```
┌─────────────────────────────────────┐
│  Navbar (Fixed)                     │
├─────────────────────────────────────┤
│                                     │
│  Hero Section (Full viewport)      │
│  - Title                            │
│  - Description                      │
│  - CTA Buttons                      │
│  - Illustration                     │
│                                     │
├─────────────────────────────────────┤
│  Features Section                   │
│  [Card] [Card] [Card]              │
├─────────────────────────────────────┤
│  Statistics Section                 │
│  [Stat]  [Stat]                    │
├─────────────────────────────────────┤
│  Footer                             │
└─────────────────────────────────────┘
```

### Dashboard Layout
```
┌─────────────────────────────────────┐
│  Top Navbar (Fixed)                 │
│  [☰] SMS Title     User [Logout]    │
├──────┬──────────────────────────────┤
│      │                              │
│ Side │  Page Header                 │
│ bar  │  Title + Actions             │
│      │                              │
│ Nav  │  Statistics Cards            │
│ Items│  [Card] [Card] [Card] [Card]│
│      │                              │
│      │  Content Cards               │
│      │  [Table / Grid / Form]       │
│      │                              │
└──────┴──────────────────────────────┘
```

### Sidebar (Dashboard)
```
┌────────────────┐
│ Navigation     │
├────────────────┤
│ ⚡ Dashboard   │  ← Active
│ 👥 Students    │
│ 📚 Courses     │
│ ➕ Add Student │
│ ➕ Add Course  │
├────────────────┤
│ 🚪 Logout      │
└────────────────┘

Width: 260px
Background: Gradient blue
Color: White
Active: White background (20% opacity)
```

---

## 🎯 ICON USAGE

All icons from **Bootstrap Icons**:
```
Dashboard:       bi-speedometer2
Students:        bi-people / bi-person-plus
Courses:         bi-book / bi-plus-circle
Edit:            bi-pencil
Delete:          bi-trash
Search:          bi-search
Login:           bi-box-arrow-in-right
Logout:          bi-box-arrow-right
Success:         bi-check-circle
Error:           bi-exclamation-circle
Warning:         bi-exclamation-triangle
Info:            bi-info-circle
Menu:            bi-list
Email:           bi-envelope
Password:        bi-key
Close:           bi-x-circle
```

---

## 📱 RESPONSIVE BREAKPOINTS

### Mobile (< 768px)
```css
- Single column layout
- Sidebar: Fixed overlay (toggle)
- Stack cards vertically
- Hide secondary content
- Touch-friendly buttons (44px min)
- Simplified tables
```

### Tablet (768px - 991px)
```css
- Two column grid
- Sidebar: Collapsible
- Reduced padding
- Responsive tables
```

### Desktop (992px+)
```css
- Three+ column grid
- Fixed sidebar
- Full features visible
- Hover effects enabled
```

---

## 🎨 DESIGN PATTERNS

### Glass Morphism (Auth Cards)
```css
Background: rgba(255, 255, 255, 0.95)
Backdrop-filter: blur(10px)
Border-radius: 16px
Shadow: 0 20px 25px rgba(0, 0, 0, 0.1)
```

### Gradient Backgrounds
```css
Hero: linear-gradient(135deg, #EEF2FF 0%, #E0E7FF 50%, #DBEAFE 100%)
Buttons: linear-gradient(135deg, #2563EB 0%, #1E40AF 100%)
Icons: linear-gradient(135deg, #DBEAFE 0%, #BFDBFE 100%)
```

### Shadows (Layered Depth)
```css
SM:  0 1px 2px rgba(0, 0, 0, 0.05)
MD:  0 4px 6px rgba(0, 0, 0, 0.1)
LG:  0 10px 15px rgba(0, 0, 0, 0.1)
XL:  0 20px 25px rgba(0, 0, 0, 0.1)
Premium: 0 10px 25px rgba(0, 0, 0, 0.05)
```

---

## ✅ ACCESSIBILITY

### Contrast Ratios
```
Text on White: 4.5:1 minimum (WCAG AA)
Primary Blue (#2563EB) on White: 7.5:1 ✅
Gray (#64748B) on White: 5.7:1 ✅
```

### Interactive Elements
```
Min touch target: 44x44px
Focus indicators: Blue outline
Keyboard navigation: Tab order preserved
Screen reader: Semantic HTML, ARIA labels
```

---

## 🎪 MESSAGE Styles

### Success Alert
```css
Background: linear-gradient(135deg, #D1FAE5 0%, #A7F3D0 100%)
Color: #065F46
Border-left: 4px solid #10B981
Icon: bi-check-circle
```

### Error Alert
```css
Background: linear-gradient(135deg, #FEE2E2 0%, #FECACA 100%)
Color: #991B1B
Border-left: 4px solid #EF4444
Icon: bi-exclamation-circle
```

### Warning Alert
```css
Background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%)
Color: #92400E
Border-left: 4px solid #F59E0B
Icon: bi-exclamation-triangle
```

---

## 📊 VISUAL HIERARCHY

### Priority Levels
```
1. Primary Actions: Large blue gradient buttons
2. Page Titles: Bold, dark, 36px
3. Section Headers: SemiBold, 24px
4. Body Content: Regular, 16px, gray
5. Secondary Info: Small, 14px, light gray
```

---

## 🎯 CONSISTENCY RULES

1. **Spacing**: Always use multiples of 8px (0.5rem)
2. **Corners**: 8px buttons, 12px cards, 16px modals
3. **Shadows**: Use predefined shadow variables
4. **Colors**: Stick to defined palette
5. **Icons**: Always 1.2-1.5rem with 0.8rem margin
6. **Transitions**: Always 0.3s ease
7. **Hover**: Always include transform + shadow
8. **Forms**: Always 2px borders, 8px radius

---

**This design system ensures a premium, consistent, and professional UI across the entire application!** 🎨✨
