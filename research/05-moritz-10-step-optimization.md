# 10-Step OpenClaw Optimization + Content System
Source: Startup Ideas Podcast (Greg Eisenberg + Moritz Kremb)

## The 10 Steps to 10x Your OpenClaw

### 1. Troubleshooting Baseline
- Create a Claude/ChatGPT project called "OpenClaw Support"
- Upload the OpenClaw docs from context7 (compressed documentation)
- Now when you ask for help, it checks actual docs instead of hallucinating

### 2. Personalization
- Key files in ~/.openclaw/workspace:
  - **agents.md** — defines agent behavior (most important file)
  - **soul.md** — defines agent personality
  - **identity.md** — agent identity
  - **user.md** — info about YOU
- Give it lots of context upfront
- Tell it to update these files when you notice things you want repeated or avoided

### 3. Memory Management
- Create memory.md for long-term memory (doesn't exist by default!)
- Enable compaction memory flush: saves everything to memory before summarizing
- Create daily memory files in a /memory folder
- Add autosave to heartbeat: every 30 minutes, check if today's memory file exists and is up to date

### 4. Model Selection
- Use the OOTH method: hook up your existing $20 ChatGPT/Claude subscription
- Set up backup models as a fallback chain (OpenAI → Anthropic → OpenRouter)
- Switch between models via Telegram by typing "models"
- Use the STRONGEST model available — smarter models resist prompt injection better

### 5. Telegram Organization
- Create separate group chats for different topics (general, to-dos, journaling, content, work)
- Use Telegram "topics" (sub-channels) within groups
- Set system prompts for each group/topic so the agent knows the context

### 6. Browser Setup
Three ways the agent can browse:
- **Web fetch** — API-based search, good for public info
- **OpenClaw managed browser** — separate Chrome profile, can use logged-in apps
- **Chrome relay** — extension that lets agent control your actual browser (use cautiously)

### 7. Skills
- Type "openclaw skills list" to see built-in skills
- Favorites: summarize (works on YouTube links, articles), notion, whisper
- Turn any repeated workflow into a skill for robustness
- Check ClawHub marketplace but AUDIT skills before installing (some have malicious code)

### 8. Heartbeat Optimization
- Runs every 30 minutes by default
- Good things to include: memory maintenance, to-do auto-update, cron health check
- Keep it lean — too many instructions burn through usage limits
- Cron jobs can be unstable, so heartbeat should verify they ran

### 9. Security Basics
- Run on a local Mac (safer than VPS — Apple's security helps)
- Add prompt injection protection in agents.md
- Store API keys in .env file OUTSIDE the workspace
- Use strong models (they resist prompt injection better)
- Principle of least access — only give access to what's needed
- Create dedicated accounts for the agent (separate Gmail, X account, etc.)

### 10. Agent-Owned Accounts
- Treat it like onboarding a new employee
- Give it its own Google account, X account, email
- Cleaner separation = safer operation

## Moritz's Content Creation System (No AI Slop)

### The 7-Step Flow
1. **Idea Capture** — automated from YouTube channel tracking, Twitter bookmarks, manual logging via Telegram
2. **Planning** — weekly plan generated from ideas list + analytics learnings
3. **Script Writing** — uses a library of past scripts/templates/styles for consistency
4. **Filming** — 10 minutes with phone, script on screen
5. **Editor Handoff** — automated asset upload to editor
6. **Posting** — auto-posts to YouTube, Instagram, TikTok
7. **Analytics** — dashboard fetches metrics, feeds back into step 1

### Why It's Not AI Slop
- Real person filming (authentic)
- Scripts based on personal library (consistent voice)
- Analytics feedback loop (data-driven improvement)
- Human review at each stage (quality control)

## Moritz's CRM System
- Google Sheet as database for leads
- Agent has access to Gmail, Calendar, WhatsApp
- Ask "who do I need to follow up with today?" → gets answer from CRM
- Can draft follow-up emails using saved templates
- Can send WhatsApp messages on your behalf

## Key Quote
"OpenClaw is like when ChatGPT first came out — buggy, rough edges, but sometimes you get these magical moments and you can see where the technology is going. Everyone will have these personal agents eventually."
