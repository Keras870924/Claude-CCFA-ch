# 03｜進階設定與多檔案 Skills

- 原始標題：Configuration and multi-file skills
- 影片連結：https://www.youtube.com/watch?v=98KaK_rn5rQ&t=20s

> 註：英文逐字稿來自 YouTube 自動字幕，已重新斷句並修正辨識錯誤（Claude/Cloud、claude.md/claw.md、SKILL.md/skill.mmp、agentskills.io 標準等）。

---

## 1. 基本欄位 vs 進階欄位

**EN.** A basic skill works with just a name and description, but here are some other advanced tips that can make your skills really effective in Claude Code. The agentskills.io open standard has many available fields. We already went over `name`, which identifies your skill—uses lowercase letters, numbers, and hyphens only, a maximum of 64 characters, and should match your directory name. The `description` is also required and tells Claude when to use the skill. This is a maximum of 1,024 characters and is the most important field—Claude uses this for matching.

**中文。** 一個最簡單的 skill，其實只要 `name` 和 `description` 兩個欄位就能運作；但下面這幾個進階技巧，能讓你的 skill 在 Claude Code 裡發揮得更好。agentskills.io 這個 open standard 提供了很多可用的欄位。前面已經介紹過 `name`：它用來辨識這個 skill，只能用「小寫字母、數字、連字號」，最多 64 個字元，而且要和資料夾名稱一致。`description` 同樣是必填欄位，用來告訴 Claude「什麼時候該使用這個 skill」；這個欄位最長 1,024 字元，是整份 skill 裡最重要的欄位——因為 Claude 是靠它來做匹配的。

---

## 2. 兩個常用的選擇性欄位：`allowed-tools` 與 `model`

**EN.** But we can also add other optional fields. One of them is the `allowed-tools` field, which restricts which tools Claude can use when the skill is active. The `model` field specifies which Claude model to use for the skill.

**中文。** 你也可以加上其他選擇性欄位。其中一個是 `allowed-tools`，它會限制：當這個 skill 被啟用時，Claude 只能使用列出來的這幾種工具。另一個是 `model`，用來指定這個 skill 要用哪個 Claude 模型來執行。

---

## 3. 寫好 description 才會被觸發

**EN.** Try to be explicit with your instructions. For example, if someone told me my job was to "help with dogs", I wouldn't know what to do—so we have to assume Claude would think the same way. A good description answers two questions: what does this skill do, and when should Claude use it? If this job description was given to me, I'd feel a little more confident I could get the job done. If your skill isn't triggering, add more keywords that match how you phrase requests.

**中文。** 寫 instructions 的時候，請盡量明確。打個比方，如果有人告訴我「你的工作是 help with dogs」，我也不知道到底要做什麼——你得假設 Claude 也會這樣想。一個好的 description 要同時回答兩個問題：這個 skill 是做什麼的？以及 Claude 應該在什麼時候用它？如果換成像這樣具體的職務描述，我就有把握能把工作做好。所以，如果你的 skill 一直沒有被觸發，那就在 description 裡多加一些「使用者實際會用到的關鍵字」。

---

## 4. 用 `allowed-tools` 限制權限

**EN.** Sometimes you want a skill that can only read files, not modify them. This could be for security-sensitive workflows, read-only tasks, or more. We have the `allowed-tools` field to make this possible. When this skill is active, Claude can only use those tools—without asking permission. No editing, no writing, no bash commands. If you omit `allowed-tools`, the skill doesn't restrict anything; Claude uses its normal permission model.

**中文。** 有時候你會希望一個 skill「只能讀檔、不能改檔」，例如：高敏感度的工作流程、純粹只讀的任務等等。`allowed-tools` 這個欄位就是為此而生的。當這個 skill 被啟用時，Claude 只會用到你列出的工具——而且不會再向你要權限：不能編輯、不能寫檔、也不能執行 bash 指令。如果你沒有設定 `allowed-tools`，這個 skill 就不會做任何限制，Claude 會回到一般的權限模型。

---

## 5. Skills 共用 context window：為什麼需要 progressive disclosure？

**EN.** Skills share Claude's context window with your conversation. When Claude wants to use a skill, it will decide to load the contents of that skill into context. However, sometimes you'll need references, examples, or utility scripts required by the skill. Cramming it all into one 20,000-line text file means you take up a lot of space in the context window—and let's be real, that's just not fun to maintain. This is where progressive disclosure comes in. Put your essential instructions in `SKILL.md` and detailed reference material in separate files that Claude reads only when needed.

**中文。** Skills 是跟整段對話「共用同一個 context window」的。當 Claude 決定要使用某個 skill 時，它會把 skill 的內容載入 context。問題是：有些 skill 會需要 reference 文件、範例、或是輔助腳本。如果你把這些全部塞進同一份兩萬行的文字檔，那會把 context window 吃掉一大塊；而且老實說，這種文件也很難維護。這就是 progressive disclosure（漸進揭露）的價值所在：把「核心 instructions」放在 `SKILL.md`，把「詳細的參考資料」拆到別的檔案，讓 Claude 只在需要的時候才去讀那些檔案。

---

## 6. 推薦的資料夾結構

**EN.** The open standard also suggests having a `scripts` folder for executable code, `references` for additional documentation, and `assets` for images, templates, or other data files relevant to that skill. Then in `SKILL.md`, link to the supporting files. Here, Claude reads `architecture.md` only when someone asks about system design. If they're asking where to add a component, it just never loads. It's like having a table of contents in the context window rather than fitting the whole document in there.

**中文。** Open standard 也建議了一套資料夾結構：用 `scripts` 放可執行的程式碼、用 `references` 放額外的說明文件、用 `assets` 放圖片、模板或其他這個 skill 會用到的資料檔。然後在 `SKILL.md` 裡用連結指向這些輔助檔案。舉例來說：只有當使用者問到 system design 時，Claude 才會去讀 `architecture.md`；如果他只是問「該把元件加到哪裡」，那這份檔案根本不會被載入。這種設計就像是「在 context window 裡放一份目錄」，而不是把整本書都塞進去。

---

## 7. 把 SKILL.md 控制在 500 行以內

**EN.** Keep `SKILL.md` under 500 lines. If you're exceeding that, then maybe consider whether this should be split up into different content.

**中文。** 把 `SKILL.md` 控制在 500 行以內。如果超過了，就該想一下：這份內容是不是應該拆成多份？

---

## 8. 用 scripts 節省 context

**EN.** Scripts in your skill directory can run without loading their contents into context. The script executes, and only the output consumes tokens. Tell Claude to run the script, not read it. This is very useful for environment validation, data transformations that need to be consistent, and operations that are more reliable as tested code than as generated code.

**中文。** 你 skill 資料夾裡的 scripts，可以「直接執行」而不需要把內容載入 context——只有腳本的「輸出」會消耗 token。所以你應該叫 Claude「執行這個腳本」，而不是「讀這個腳本」。這個技巧在以下情境特別好用：檢查執行環境、需要每次結果一致的資料轉換、或是「用測試過的程式碼」會比「臨場生成的程式碼」更可靠的操作。

---

## 9. 重點整理

**EN.** Skills support metadata fields. `name` and `description` are required; `allowed-tools` restricts available tools and `model` specifies which Claude model to use. Descriptions need specific actions and trigger phrases to match for reliability. For larger skills, use progressive disclosure: keep your `SKILL.md` file under 500 lines and link to supporting files that load only when needed. Scripts can execute without loading their contents, keeping context efficient.

**中文。** 重點整理：Skills 支援的 metadata 欄位中，`name` 和 `description` 是必填，`allowed-tools` 用來限制可用工具，`model` 用來指定使用哪個 Claude 模型。description 必須包含「具體動作」與「觸發語」，匹配才會穩定。比較大的 skill 要用 progressive disclosure：把 `SKILL.md` 控制在 500 行以內，並用連結把其他檔案放在外面，等需要時才載入。Scripts 可以直接執行，不必把內容讀進 context，讓 context 用得更精省。
