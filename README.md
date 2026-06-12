\# Eye Care \& Quran Ayat Reminder 👁️📖



An automated Windows background application built with Python and Tkinter that helps control screen time fatigue by enforcing mandatory screen breaks. During the break, it locks the screen and displays beautiful, randomly selected Quranic verses along with their Arabic text, Bengali transliteration (pronunciation), and Bengali meaning.



\## Features ✨

\- \*\*Smart Break Enforcement:\*\* Automatically locks the screen every 80 minutes for a 3-minute mandatory break.

\- \*\*Strict Key Blocking:\*\* Blocks system keys (`Win`, `Alt+F4`, `Tab`, `Esc`) during breaks to prevent accidental or intentional bypass.

\- \*\*Rich Database:\*\* Loaded with 250+ inspiring and comforting Quranic Ayats.

\- \*\*Triple-Layer Display:\*\* Displays Arabic text, Bengali pronunciation (Transliteration), and Bengali translation beautifully centered.

\- \*\*Anti-Clipping Design:\*\* Automatically wraps long verses safely (`wraplength`) so text never cuts off regardless of the display resolution.

\- \*\*Silent Background Run:\*\* The `.pyw` extension ensures it runs invisibly in the background without opening any command prompt windows.



\## UI Preview Design 🎨

\- \*\*Background:\*\* Fullscreen pitch black (`#000000`) for maximum eye relaxation.

\- \*\*Arabic Text:\*\* Deep elegant Red (`#A34A58`) in large Traditional Arabic font.

\- \*\*Transliteration:\*\* Soft Premium Gold (`#D4AF37`) for crystal-clear readability.

\- \*\*Translation:\*\* Subtle calming gray (`#A0A0A0`) with Surah references.



\## Project Structure 📁

```text

├── eyecare\_remind.pyw   # Main application script (GUI \& Timer logic)

├── ayats\_db.json        # Database containing 250 Ayats with pronunciation \& meaning

└── README.md            # Documentation file

