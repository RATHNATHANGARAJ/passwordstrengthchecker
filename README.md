Intern ID : CITS1O72
Password Strength Checker
 Description
A **Password Strength Checker** is a tool that analyzes a user's password in real-time and provides feedback on how secure it is. It evaluates various characteristics of the password and assigns a strength rating, helping users create stronger, more secure passwords.
Core Features
- Real-time strength analysis as the user types
- Visual strength indicator (progress bar or meter with color coding)
- Strength levels: Weak / Fair / Good / Strong / Very Strong
- Show/Hide password toggle
Validation Checks
- Minimum length requirement (e.g., 8+ characters)
- Uppercase & lowercase letter detection
- Number/digit detection
- Special character detection (!@#$%^&*)
- Common password detection (e.g., "password123")
- Repeated character detection
- Dictionary word detection
Feedback & Suggestions
- Checklist showing which criteria are met/unmet
- Actionable tips to improve the password
- Entropy score (bits of randomness)
- Estimated time-to-crack display
UX Enhancements
- Copy-to-clipboard button
- Password generator (suggest a strong password)
- Confirm password match validation
- Accessibility support (ARIA labels, screen reader friendly)
Technologies Used

| Layer | Technology |
|---|---|
| **Frontend UI** | HTML5, CSS3, JavaScript (Vanilla or React/Vue) |
| **Styling** | Tailwind CSS / Bootstrap / Custom CSS |
| **Logic/Algorithm** | JavaScript (regex, entropy calculation) |
| **Library (optional)** | `zxcvbn` – a popular open-source password strength estimator by Dropbox |
| **Icons** | Font Awesome / Lucide Icons / Heroicons |
| **Animations** | CSS transitions / Framer Motion (React) |
| **Build Tool** | Vite / Webpack / Create React App |
| **Testing** | Jest / Vitest for unit testing the strength logic |

