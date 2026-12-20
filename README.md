# 耀的 Muse 空间与技能插件

2026-12-20 上传。包含最近做的 Muse 空间（Spaces）导出文件与自定义技能插件（Skills）。

## 空间 spaces/

以下 7 个为静态空间，已导出为单文件 HTML，下载后浏览器打开即可玩：

| 文件 | 名称 | 说明 |
|---|---|---|
| `spaces/2026nian-du-ren-ge-dang-an.html` | 2026年度人格档案 | 20题测年度总结人格，8型称号+稀有度+五维雷达 |
| `spaces/sheng-dan-ren-ge-ce-shi.html` | 圣诞人格测试 | 20题测圣诞人格，8型（圣诞老人/驯鹿/精灵/雪人/姜饼人/圣诞树/壁炉/格林奇） |
| `spaces/liang-ti-ding-ren-ge.html` | 两题定人格 | 核心2题定主型+10题占比，牛仔/天使/仙女/骑士四型 |
| `spaces/shi-bing-shi-ren-guo-wang.html` | 士兵·诗人·国王 | 15题测三原型占比 |
| `spaces/e-du-xiao-piao-ce-shi.html` | 恶毒小票测试 | 20题五维恶毒指数，毒舌小票风结果页 |
| `spaces/dong-wu-su-xqi-zong-zui-xi-you-du-ce-shi.html` | 动物塑×七宗罪稀有度测试 | 20题动物塑+七宗罪双标签，含稀有度 |
| `spaces/shi-er-xi-qing-gan-ren-ge-ce-shi.html` | 十二系情感人格测试 | 20题十二系情感人格+七宗罪双标签 |

以下 5 个为全栈空间（带服务端数据/动作），平台不支持导出为单文件 HTML，源码未上传，仅在此列明：

| 名称 | slug | 说明 |
|---|---|---|
| 绿带学习打卡 | `lu-dai-xue-xi-da-qia` | 六西格玛绿带考试打卡：倒计时、专注计时、25周路线图、错题本 |
| AI群聊工作室 | `aiqun-liao-gong-zuo-shi` | 多AI成员群聊，@成员经连接器转达回复 |
| 无限画布 | `wu-xian-hua-bu` | 节点式创作画布，提示词/参数连线生成，素材与历史管理 |
| 批量视频生成插件画布 | `pi-liang-shi-pin-sheng-cheng-cha-jian-hua-bu` | 批量视频生成项目与镜头管理画布 |
| 耀的 Muse Dash | `yao-de-muse-dash` | 个人看板，可在页内给 Muse 下指令 |

## 技能插件 skills/

14 个自定义技能，每个目录含 `SKILL.md`（部分含 `skill.yaml` 与脚本）：

- `animated_short_film_pipeline`：AI短片流水线，从角色到成片
- `batch_video_generation`：批量视频生成插件，规划镜头并执行生成
- `film_prompt_director`：六段式电影提示词导演
- `generated_video_segments`：长视频分段生成的方法与约束
- `interactive_artifact_acceptance`：交互空间交付前核心动作验收
- `muse_video_prompt_library`：视频提示词库，查同类结构改写
- `original_golden_lines`：原创金句写作，例句学质量不仿句式
- `phone_wallpaper_reference`：按参考图与手机原生分辨率做壁纸
- `public_page_scraping`：用 Scrapling 解析公开页面
- `sixteen_working_modes`：16模式工作法（6条常开）
- `social_publishing_surface_check`：社交平台代发前核查
- `social_reach_restriction_check`：判断帖子是否被限流的核查方法
- `technical_training_materials_check`：技术培训材料交付前核查
- `virtual_film_crew`：AI虚拟剧组，五角色视角过方案

注：技能文件为个人工作流记录，含个人项目名等上下文；不含密钥、令牌与密码（上传前已扫描）。
