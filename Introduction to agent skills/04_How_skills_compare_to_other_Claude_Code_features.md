# 04｜Skills 跟 Claude Code 其他功能的差異

- 原始標題：How skills compare to other Claude Code features
- 影片連結：https://www.youtube.com/watch?v=IgNN4v0BJdU

> 註：英文逐字稿來自 YouTube 自動字幕，已重新斷句並修正辨識錯誤（Claude/Cloud/claw、CLAUDE.md/cloud.md、subagent/sub aent 等）。

---

## 1. Claude Code 的客製化選項

**EN.** Claude Code offers several customization options: skills, `CLAUDE.md`, subagents, hooks, MCP servers. They solve different problems. Knowing when to use each prevents you from building the wrong thing. So let's run them down.

**中文。** Claude Code 提供了好幾種客製化的方法：skills、`CLAUDE.md`、subagents、hooks、MCP servers。它們解決的問題並不相同；知道什麼時候該用哪一種，可以避免你選錯工具。下面就一一比較它們。

---

## 2. Skills vs CLAUDE.md

**EN.** `CLAUDE.md` loads into every conversation, always. So if you want Claude to use TypeScript strict mode in this project, put it in your `CLAUDE.md` file. Skills load on demand—when Claude matches a request. Your PR-review checklist doesn't need to be in the context when you're writing new code; it activates when you ask for a review. So use `CLAUDE.md` for project-wide standards that always apply: constraints like "never modify the database schema", framework preferences, and coding style. Then use skills for task-specific expertise—knowledge that's only relevant sometimes—and detailed procedures that would clutter every prompt.

**中文。** `CLAUDE.md` 會在「每一次對話」都被載入，永遠都在。因此，如果你希望 Claude 在這個專案永遠使用 TypeScript strict mode，那就寫進 `CLAUDE.md`。Skills 則是 on-demand 載入：只有當 Claude 比對到請求時才啟用。你寫的 PR-review checklist 在你「寫新功能」的時候根本不需要進來，它要等到你「請 Claude 做 review」時才會啟用。所以原則是這樣：`CLAUDE.md` 用來放「永遠都該套用的專案層級規範」——像是「never modify the database schema」這類硬性限制、framework 偏好、coding style；Skills 則用來放「特定任務才需要的專業知識」——只在某些場合會用到的知識，以及那些「放在每一段對話都會讓 context 變雜亂」的詳細流程。

---

## 3. Skills vs Subagents

**EN.** Skills add knowledge to your current conversation. When a skill activates, its instructions join the existing context. Subagents run in a separate context. They receive a task, work on it independently, and return results. They're isolated from your main conversation. Use subagents when you want to delegate a task to a separate execution context, you need different tool access than the main conversation has, or you want isolation between delegated work and your main context. Use skills when you want to enhance Claude's knowledge for the current task and the expertise applies throughout that conversation.

**中文。** Skills 是把「知識」加進「你目前的這段對話」裡——當一個 skill 被啟用時，它的 instructions 會加入既有的 context。Subagents 則是跑在「另一段獨立的 context」裡：它接到一個任務，獨立執行、最後把結果回傳；它和你的主對話是隔離的。什麼時候用 subagent？當你想「把一個任務委派出去、讓它在另一個執行環境裡跑」、當你「需要的工具權限和主對話不一樣」、或當你「希望委派工作和主 context 互相隔離」。什麼時候用 skill？當你只是想「在這個任務上幫 Claude 的知識做加強」、而且這份專業知識「對整段對話都適用」。

---

## 4. Skills vs Hooks

**EN.** Hooks fire on events. A hook might run a linter every time Claude saves a file, or validate input before certain tool calls. They're event-driven, while skills are request-driven—they activate based on what you're asking. So use hooks for operations that should run on every file save, validation before specific tool calls, or automated side effects of Claude's actions. Then use skills for knowledge that informs how Claude handles requests—guidelines that affect Claude's reasoning.

**中文。** Hooks 是「在事件發生時被觸發」。一個 hook 可能會在 Claude 每次存檔時跑 linter，或是在某些 tool call 之前先去驗證輸入。它是 event-driven。Skills 則是 request-driven——根據你「在問什麼」來決定要不要啟用。所以：那些「每次存檔都該跑」、「特定 tool call 之前一定要驗證」、或是「Claude 動作後要自動做的副作用」，請用 hooks；那些「會影響 Claude 處理請求的知識」、「會影響 Claude 推理過程的指引」，請用 skills。

---

## 5. 一個典型的搭配方式

**EN.** A typical setup might include a `CLAUDE.md` file for always-on project standards, skills for task-specific expertise, and hooks for automated operations. Each handles its own specialty. Don't force everything into skills when another option fits best. You can use multiple at a time.

**中文。** 一個常見的搭配是這樣：`CLAUDE.md` 用來放「永遠都套用的專案規範」、Skills 用來放「特定任務的專業知識」、Hooks 用來做「自動化的操作」。每一種都有自己的擅長領域。不要把所有東西都硬塞進 skills——其他工具更適合的時候，就用其他工具。它們是可以同時並用的。

---

## 6. 重點整理

**EN.** Skills provide automatic, task-specific expertise. `CLAUDE.md` is for always-on instructions. Subagents run in isolated context. Hooks fire on events. MCP provides external tools. Use skills when you have knowledge that Claude should apply automatically when the topic is relevant, and combine them with other features for comprehensive customization.

**中文。** 重點整理：Skills 提供「自動觸發、針對特定任務」的專業知識；`CLAUDE.md` 是「永遠在」的指令；Subagents 跑在「獨立 context」裡；Hooks 由「事件」觸發；MCP 則提供「外部工具」。當你的需求是「希望 Claude 在主題相關時自動套用某份知識」，就用 skill；至於更全面的客製化，就把它跟其他功能搭配使用。
