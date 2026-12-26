# 鸡毛灰上天 · 工具与教程资料

先看你想做什么。PDF是阅读/提示词资料；Skill是带SKILL.md的完整文件夹；ZIP只是包装方式，不代表免安装软件。**各项主用法已标清，不要把所有PDF都当成一键安装包。**

固定领取总页：https://kcngyrcrpy2n.feishu.cn/wiki/Unjdw5wohizE6FkD4cMcQrUqnJc

## 做视频

### 用数字人替你出镜｜HeyGen入门

**用法：打开PDF照着操作，不用安装Skill。**

[下载教程PDF](pdf/heygen-beginner-guide.pdf)。介绍现成数字人、本人数字分身和第一条口播视频。需要自己的HeyGen账号；套餐/积分内容为2026年8月快照，以[官网](https://www.heygen.com/pricing)及账户当前页面为准。不是工作台HeyGen API自动化插件。

### 给口播加重点文字与语义动效｜公开基础Skill

**用法：下载完整Skill ZIP，交给电脑AI助手检查并安装。**

[下载Skill ZIP](downloads/remotion-semantic-effects-public-v1.0.0.zip) · [查看完整Skill](skills/remotion-semantic-effects)。原4页PDF只有提示词，缺少引用规则和检查脚本；现在提供完整公开基础文件夹。具体项目组件仍需生成和验证，**不包含生产Pro组件库，不能承诺复刻作者同款效果**。

### 真人素材自动剪辑｜四模块工作流

**用法：把下面整段复制给电脑AI助手。**

> 帮我检查并安装四模块口播剪辑工作流：https://github.com/jimaofeishangtian-ai/agent-video-pipeline 。先读取仓库说明，检查本机能力及ChatCut、HyperFrames、Seedance、Remotion的实际可用条件，告诉我缺什么、哪些可能收费。先不付费生成，不渲染或导出，已有项目不要覆盖。

对应原《四模块自动剪辑完整提示词V3》，在飞书并入既有「口播视频剪辑助手」。PDF不含脚本、模板和阶段规则；仓库含这些文件。历史公开版v2.1.0以ChatCut总装，不等同作者当前私人Remotion主时间轴路线；沿用项目已确认流程。这次未重新实跑全部制作服务。

### 把旅行相册做成 3D 博物馆｜travel-jimao-skill

[下载完整 Skill ZIP](downloads/travel-jimao-skill-v11.zip) · [查看安装说明和工具清单](skills/travel-jimao-skill)

把 ZIP 解压到电脑，交给能执行本地命令的助手，或按说明手动运行。需要 Python 3.10+ 和支持 WebGL 的浏览器。基础模式能折叠重复照片、按目录线索初分、生成足迹和护照。导入视频与导出 MP4 需要 FFmpeg 和 FFprobe，启动时可尝试自动补装。画面语义分类需另备本地模型。

## 学习与知识管理

### 让AI记住项目资料｜Obsidian第二大脑

**用法：下载PDF发给有本机操作能力的Codex，再发送一句话。**

[下载配置提示词PDF](pdf/obsidian-second-brain-prompt.pdf)

> 按这份PDF帮我配置Obsidian第二大脑。先检查并保护我的现有知识库，问清本次允许整理哪些资料。先检索再读取，只保存适合长期保留的内容；没有真实定时执行能力就明确说明，不把写在提示词里当成已启用。

它是完整配置提示词，不是现成软件或独立Skill；效果依赖本机文件权限与Obsidian。不会因上传PDF自动读取所有历史聊天。

### 把书、课程或人物研究变成可复用方法｜AI蒸馏

**用法：复制对应的一段给电脑AI助手，不把PDF当工具本体。**

> 我想把有权使用的书籍、课程或长文整理成可重复调用的方法。先检查并按上游说明安装 https://github.com/kangarooking/cangjie-skill 。先记录版本、检查引用与脚本，再问清资料范围。先输出草稿、来源和验证记录，不自动覆盖已有Skill。

人物视角使用另一引擎：

> 我想从有来源的资料中提炼人物思考方法。先检查并按上游说明安装 https://github.com/Yeadon8888/cangjie-skill 。先记录版本和依赖，再问清对象与资料。区分原话、推断和评价，不冒充本人；先交草稿与来源。

两个同名仓库用途不同，按需选一个。第三方上游项目，保留原作者与许可；PDF是安装/方法说明，没有完整脚本、参考和模板。不能把摘要说成蒸馏，也不能保证“完整复制一个人的思维”。

## 做选择与生活查询

### 犹豫转行、副业或项目取舍｜四人决策圆桌

**用法：PDF直接发给能读附件的AI，不必先装Skill。**

[下载完整PDF](pdf/roundtable-user-guide-v1.4.0.pdf)

> 请读取这份PDF的《圆桌运行指令》全文，按流程帮我推演。我的问题是……

PDF已包含主持流程与15位人物方法摘要。要长期调用再[下载Skill ZIP](downloads/life-decision-roundtable-v1.4.0.zip)。单助手可模拟四视角，真正分席需要宿主能力和授权；不等于四位真人参与或四份独立证据。

### 查生活中的成本、收益和避坑依据｜高性价比人生指南

**用法：直接打开[作者在线检索页](https://eternity4719.github.io/HowToLiveBetter/)，输入关键词。不用安装Skill。**

原PDF为2026-10-06的414页快照，现在线版持续更新，优先用原站，避免把旧条目当现行事实。需要离线PDF或Agent检索时到[原作者仓库](https://github.com/eternity4719/HowToLiveBetter)按说明领取完整正文和配套Skill；配套Skill需访问正文，只有PDF不能复刻在线筛选和自动更新。原作者eternity4719，正文CC BY4.0，本库仅链接，不冒充自创。

## 配置AI工具

### 在Codex里配置国产模型｜CC Switch操作教程

**用法：打开PDF，按步骤配置软件；不是Skill。**

[下载教程PDF](pdf/codex-chinese-model-setup.pdf) · [CC Switch官方仓库](https://github.com/farion1231/cc-switch)

需要Codex、CC Switch及自己的模型账号/额度。PDF为2026-07-29界面示例，当前版本按官方说明核对预设、协议转换和模型能力。不是OpenAI官方切换插件；不能承诺所有模型保留所有Codex能力。密钥由本人在本机配置，不发群聊。

---

[八份资料逐项判断](docs/resource-decisions.md)。文件保持原正文，不将计划功能写成已实现。下载链接是GitHub外链，不是已上传到飞书的附件。工具/模型可能收费；本次只整理分享资料，没有安装到用户系统、调用付费制作或渲染视频。
