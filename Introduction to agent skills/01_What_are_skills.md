# 01｜什麼是 Skills？

- 原始標題：What are skills?
- 影片連結：https://www.youtube.com/watch?v=bjdBVZa66oU

> 註：英文逐字稿來自 YouTube 自動字幕。為方便對照影片畫面，下方已重新斷句、修正自動辨識的常見錯字（例如把 Claude 誤聽成 Cloud／claw、把 claude.md 誤聽成 claw.md、把 subagent 誤聽成 sub aent 等），中文段落則為對應翻譯。

---

## 1. 為什麼需要 Skills？

**EN.** Every time you explain your team's coding standards to Claude, you're repeating yourself. Every PR review, you redescribe how you want feedback structured. Every commit message, you remind Claude of your preferred format. And skills fix this.

**中文。** 你每一次跟 Claude 解釋團隊的程式碼規範，其實都是在重複自己；每一次 PR review，你都得再描述一遍你想要的 feedback 格式；每一次 commit message，你都要再次提醒 Claude 你偏好的寫法。Skills 就是用來解決這件事的。

---

## 2. Skill 是什麼？

**EN.** A skill is a Markdown file that teaches Claude how to do something once, and Claude applies that knowledge automatically whenever it's relevant. Agent skills are folders of instructions, scripts, and resources that agents can discover and use to do things more accurately and efficiently. With Claude Code, we have the `SKILL.md`. The description is how Claude decides whether to use the skill. When you ask Claude to "review this PR", it matches your request against available skill descriptions and finds this one. Claude reads your request, compares it to all available skill descriptions, and activates the ones that match.

**中文。** Skill 就是一個 Markdown 檔，你只需要教 Claude 一次「該怎麼做某件事」，之後只要遇到相關情境，Claude 就會自動套用這份知識。所謂的 agent skills，是一組裝著「指令、腳本、資源」的資料夾，Agent 可以發現它們、並且使用它們，把任務做得更精準、更有效率。在 Claude Code 裡，這份檔案叫做 `SKILL.md`。其中的 description（描述）是 Claude 用來判斷「要不要使用這個 skill」的依據。當你叫 Claude 「review this PR」，它會把你的請求拿去跟所有可用 skill 的 description 比對，找到吻合的那一個。Claude 會讀你的請求、對照所有 skill 的描述，然後啟用相符的那幾個。

---

## 3. Skills 可以放在哪裡？

**EN.** You can store skills in a few places depending on who needs them. Personal skills go in the home directory and follow you across all your projects. These are your preferences—your commit message style, your documentation format, how you like code explained. Project skills go in `.claude/skills` inside the root directory of your repository. Anyone who clones the repository gets these skills automatically. This is where team standards live: like your company's brand guidelines, preferred fonts, and the colors you use for web design.

**中文。** 依照「誰會用到它」，Skills 可以放在幾個不同的位置。Personal（個人）skills 放在你的家目錄底下，會跟著你跑到任何專案；這類通常是個人偏好——例如你的 commit message 風格、文件格式，或是你喜歡 Claude 用什麼方式解釋程式碼。Project（專案）skills 則放在 repository 根目錄下的 `.claude/skills` 裡；只要任何人 clone 了這個 repository，就會自動拿到這些 skills。這裡放的就是團隊規範——像是公司的 brand guidelines、指定字型、網頁設計用的色票。

---

## 4. Skills 跟其他客製化機制有什麼不同？

**EN.** Claude Code has several ways to customize behavior. Skills are unique because they're automatic and task-specific. `CLAUDE.md` files load into every conversation. If you want Claude to always use TypeScript strict mode, that goes in your `CLAUDE.md` file. Skills, on the other hand, load on demand when they match your request. Only the name and description load up front, so it doesn't fill up your entire context window. Your PR review checklist doesn't need to be in the context when you're debugging—it loads when you actually ask for a review. Slash commands require you to type them; skills don't. Claude applies them when it recognizes the situation.

**中文。** Claude Code 有好幾種方式可以調整它的行為，而 Skills 的獨特之處在於：它是「自動的」、而且是「針對特定任務」。`CLAUDE.md` 會在每一次對話都被載入；如果你希望 Claude 在這個專案永遠使用 TypeScript strict mode，那就寫進 `CLAUDE.md`。Skills 則相反，它是 on-demand 載入——只有當你的請求跟它對得上時才載入。一開始只會載入它的 name 與 description，不會把整份內容塞進 context window。你寫的 PR review checklist 在你 debug 的時候根本不需要進來，它只會在你真正請 Claude 做 review 的時候才被載入。Slash commands 需要你親自打出指令來觸發；Skills 不用，Claude 自己辨識到情境就會套用。

---

## 5. 什麼樣的東西最適合做成 Skill？

**EN.** Skills work best for specialized knowledge that applies to specific situations: code review standards your team follows, commit message formats that you prefer, brand guidelines of your organization. If you find yourself explaining the same thing to Claude repeatedly, that's a skill waiting to be written.

**中文。** Skills 最適合用來放「特定情境下才會用到的專業知識」，例如：團隊遵守的 code review 標準、你偏好的 commit message 格式、公司的 brand guidelines。一個簡單的判斷準則是：只要你發現自己反覆對 Claude 解釋同一件事，那就是一個還沒被寫出來的 skill。
