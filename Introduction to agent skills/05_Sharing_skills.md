# 05｜分享你的 Skills

- 原始標題：Sharing skills
- 影片連結：https://www.youtube.com/watch?v=OCBi3eScNLk

> 註：英文逐字稿來自 YouTube 自動字幕，已重新斷句並修正辨識錯誤（Claude/Cloud/claw、subagent/sub aent、`.claude/skills`、`.claude/agents` 等路徑）。

---

## 1. 為什麼要分享 Skills？

**EN.** Skills become more valuable when shared. A PR-review skill that only you use is helpful. The same skill shared across your team standardizes code review and provides a consistent experience across your organization—which is much better. Here are ways you can share your skills.

**中文。** 一個 skill 只要被分享，價值就會放大。一個只有你自己在用的 PR-review skill 已經很實用；但同一個 skill 如果整個團隊一起用，就能把 code review 標準化，讓整個組織得到一致的體驗——這樣更有價值。下面是幾種分享 skills 的方式。

---

## 2. 方式一：把 skills commit 進 repository

**EN.** The simplest sharing method is committing skills to your repository. Place them in `.claude/skills`. Anyone who clones the repository gets these skills automatically—no extra installation, just what you're doing already. When you push updates, everyone gets them on the next pull. This works well for team coding standards, project-specific workflows, and skills that reference your codebase.

**中文。** 最簡單的分享方式，就是把 skills commit 到你的 repository 裡，放在 `.claude/skills` 底下。只要有人 clone 這個 repository，就會自動拿到這些 skills——不需要額外安裝，就跟你現在的工作流程一樣。你 push 更新之後，其他人下一次 pull 就會拿到。這個方式很適合用來分享：團隊的 coding standards、專案專屬的 workflow、以及會引用到你 codebase 的 skills。

---

## 3. 方式二：透過 Plugins 散布

**EN.** Another way to distribute your skills is through plugins. Think of plugins as ways to extend Claude Code with custom functionality, designed to be shared across teams and projects. In your plugin project, create a directory called `skills`. This will follow a similar file structure to the `.claude` directory in our project, with the name of the skill and a `SKILL.md` file. After you distribute your plugin to a marketplace, other users can download it into Claude Code for themselves. This is best if your skills have functionality that isn't too project-specific and can be used by the community.

**中文。** 另一種分享方式是透過 plugins。你可以把 plugin 想成是「替 Claude Code 加上自訂功能」的方式，但它本來就是設計來「跨團隊、跨專案分享」用的。在你的 plugin 專案裡，新增一個叫 `skills` 的資料夾——它的檔案結構和我們專案裡的 `.claude` 目錄類似：每個 skill 一個資料夾，裡面放一份 `SKILL.md`。當你把 plugin 發布到 marketplace 之後，其他使用者就可以把它下載進自己的 Claude Code。這個方式最適合：「不太綁定特定專案、可以被社群通用」的 skills。

---

## 4. 方式三：Enterprise 全公司部署

**EN.** Administrators can deploy skills organization-wide through managed settings. Enterprise skills take highest priority. Like we discussed before, they override personal, project, and plugin skills with the same name. This is for mandatory standards, security requirements, compliance workflows, and coding practices that must be consistent across the organization. Keyword: must.

**中文。** 管理員可以透過 managed settings，把 skills 部署到整個組織。Enterprise skills 擁有最高優先級——前面提過，它會覆蓋同名的 personal、project 和 plugin skills。這個方式是用來部署：必須強制一致的標準、資訊安全要求、法遵流程、以及整個組織都必須遵守的 coding practice。關鍵字是 「must」（必須）。

---

## 5. Subagents 不會自動繼承 Skills

**EN.** Here's something that surprises people: subagents don't automatically see your skills. When you delegate a task to a subagent, it starts with a fresh, clean context. Built-in agents like the Explore, Plan, and Verify can't access skills at all. Only custom subagents you define can use them—and only when you explicitly list them.

**中文。** 這一點很多人會搞錯：subagents 不會自動看到你的 skills。當你把一個任務委派給一個 subagent 時，它的 context 是「全新、乾淨」的，從零開始。內建的 agents（例如 Explore、Plan、Verify）完全無法使用 skills。只有「你自己自訂的 subagent」才能使用 skills——而且必須明確列出哪些 skills 才會被載入。

---

## 6. 怎麼讓 Subagent 帶 Skills？

**EN.** To create a custom subagent with skills, add an `agent.md` file in `.claude/agents`. The `skills` field lists which skills to load. These skills are loaded when the subagent starts—not on demand like in the main conversation. So take that into consideration. First, ensure the skills exist. Okay, it exists. Then create the subagent using the Claude Code subagent creator. If you have a subagent you want to add these skills to already, just go to the existing `agent.md` file, then create the `skills` field and add your skills. When you delegate to the subagent, it has both skills loaded and applies them to every single task.

**中文。** 想要讓自訂的 subagent 帶 skills，請在 `.claude/agents` 底下放一份 `agent.md`，並在 `skills` 欄位列出要載入的 skills。注意：這些 skills 是在 「subagent 啟動時」就一次載入，不像主對話那樣 on-demand 載入——這點要先想清楚。流程是這樣：先確認那些 skills 確實存在；確認 OK 後，用 Claude Code 的 subagent creator 建立 subagent。如果你已經有現成的 subagent，那就直接打開它的 `agent.md`，新增 `skills` 欄位、把要的 skills 列上去。之後你委派任務給這個 subagent 時，它就會帶著這些 skills 啟動，並把它們套用到每一個任務上。

---

## 7. 什麼時候用「Subagent + Skills」這種組合？

**EN.** This pattern works really well when you want isolated task delegation with specific expertise—different subagents need different skills (front-end reviewer versus back-end reviewer), and you want to enforce standards on delegated work without relying on prompts. Only list skills that are always relevant to the subagent's purpose.

**中文。** 這個 pattern 特別適合幾種情境：你想把任務委派出去、讓它在獨立 context 裡跑，但又希望它帶有特定的專業；不同 subagent 需要不同的 skills，例如「前端 reviewer」和「後端 reviewer」要載的東西就不一樣；你不想單靠 prompt 來逼委派出去的工作守規矩，而是想用 skills 強制套用。要記得：只列出「對這個 subagent 永遠都相關」的 skills。

---

## 8. 重點整理

**EN.** Share skills through project directories for team access, plugins for cross-repository distribution, or enterprise deployment for organization-wide standards. Subagents don't inherit skills automatically, so list them explicitly in the subagent's `skills` field. Built-in agents can't access skills—only custom subagents can, in your `.claude/agents`. Skills load when the subagent starts, so only list skills that are always relevant to its purpose.

**中文。** 重點整理：要分享 skills，可以走「放進專案資料夾」（適合團隊內部）、「做成 plugin」（適合跨 repository 散布）、或「enterprise 部署」（適合全組織標準）這三條路。Subagents 不會自動繼承 skills，所以一定要在 subagent 的 `skills` 欄位裡明列出來。內建的 agents 沒辦法用 skills，只有放在 `.claude/agents` 底下的自訂 subagents 才能用。Skills 是在 subagent 啟動的瞬間載入，因此請只列出「對它永遠都相關」的那些。
