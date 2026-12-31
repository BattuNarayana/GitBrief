# GitBrief — AI-Powered GitHub Engineering Brief

> **Turn any GitHub profile into an instant AI-powered engineering brief.**

A full-stack, AI-driven analytics dashboard that transforms noisy GitHub profiles into a crisp, readable engineering brief — blending real-time API orchestration, Redis caching, interactive Chart.js visualizations, and Google Gemini summarization inside a modern, animated interface.

---

### ► Get The Application

Access the latest release on the **[GitHub Releases page](https://github.com/BattuNarayana/git-brief/releases)**.

---

### Key Features

GitBrief helps recruiters, hiring managers, and developers evaluate GitHub activity in seconds instead of clicking through dozens of repositories and long READMEs:

* **🚀 Landing Experience & Command Flow:** Opens with a clean product overview and featured developer profile (`BattuNarayana`), then transitions smoothly into the interactive analyzer dashboard.
* **📌 Core Profile Overview:** Displays avatar, name, bio, company, location, join date, and key KPIs (followers, repos, streak) with animated count-up metrics.
* **⭐ Pinned Repositories:** Fetches highlighted projects using the GitHub GraphQL API with 3D-tilt glass cards, language badges, topic tags, stars, and forks.
* **🧠 AI Developer Persona:** Generates a concise Google Gemini summary of the developer’s stack, focus areas, and engineering strengths.
* **🤖 AI README Summarizer:** Produces instant, structured bullet-point summaries of any repository’s README inside a sleek modal dialog.
* **🔥 Activity Streak Analysis:** Computes the user’s longest contribution streak from real GitHub event data.
* **🎨 Interactive Top Languages Visualization:** Dynamic Chart.js doughnut ring with live center percentage readout, synchronized legend bars, and click-to-filter repository browsing.
* **📜 Latest Repositories Feed:** Lists recent repositories with metadata, topic pills, language cross-filtering, and paginated loading.
* **✨ Lively, Responsive UI:** Animated commit-graph canvas backdrop, glassmorphic bento panels, cursor-tracking spotlight hover effects, rotating avatar ring, and persistent Light/Dark theming.
* **🔗 Shareable URLs:** Deep-link directly to any profile via query parameters (`/?q=username`).

---

### Technology Stack

**Backend**
* **Language:** Python 3
* **Framework:** Flask
* **APIs:** GitHub REST API (v3), GitHub GraphQL API (v4), Google Gemini API
* **Caching:** Redis (via Docker) for caching user profiles, repositories, activity, and AI summaries
* **Configuration:** `python-dotenv` for environment management
* **Testing:** `pytest` for backend validation

**Frontend**
* **Structure:** HTML5 + Vanilla JavaScript (ES6+)
* **Styling:** Tailwind CSS + Custom CSS Variables, Flexbox, Grid, keyframe animations, and glassmorphism
* **Visualization:** Chart.js + custom HTML5 Canvas (animated commit-graph backdrop)
* **Behavior:** Asynchronous data fetching, dynamic DOM updates, URL state management, and persistent theme toggle

**DevOps & Packaging**
* **Containerization:** Docker for local Redis caching
* **Version Control:** Git & GitHub
* **Logging:** Console-based structured logging

---

### Installation & Usage (Local Development)

To run **GitBrief** locally from source:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/BattuNarayana/git-brief.git
   cd git-brief
   ```

2. **Create and configure the `.env` file:**
   ```env
   GITHUB_TOKEN=ghp_YourGitHubPersonalAccessToken
   GEMINI_API_KEY=YourGoogleGeminiAPIKey
   REDIS_URL=redis://localhost:6379
   ```
   *(Generate keys via GitHub Developer Settings and Google AI Studio.)*

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the Redis container:**
   ```bash
   docker run -d --name redis-stack -p 6379:6379 -p 8001:8001 redis/redis-stack:latest
   ```
   *(If the container already exists, run `docker start redis-stack`.)*

5. **Run the Flask application:**
   ```bash
   python app.py
   ```

6. **Open the dashboard:**
   ```text
   http://127.0.0.1:5001
   ```

7. **Run backend tests (optional):**
   ```bash
   pytest
   ```

---

### License

This project is licensed under the MIT License.  
See the `LICENSE` file for full details.