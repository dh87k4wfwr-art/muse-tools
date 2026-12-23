# Muse 工具箱

ABEI 的 Muse 助手这几天安装适配的工具，统一备份在这里。

## Skills（`skills/`）

| Skill | 用途 | 来源 |
|---|---|---|
| `nuwa_distill` | 女娲蒸馏：输入人名，调研公开资料，提炼心智模型、决策启发式与表达风格，生成人物视角 skill | [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)（MIT，作者花叔 Huashu）适配 |
| `last30days_research` | 调研话题/人物/公司最近 30 天的真实讨论，按互动量排序并交叉验证，合成带引用的简报 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)（MIT）适配，数据层换成 Muse 现有搜索，不读浏览器 cookie |
| `concat_video_editing` | 用本地 Concat 编辑器剪视频：裁剪、字幕、标题、导出 | [jub0t/Concat](https://github.com/jub0t/Concat) 0.2.14 |
| `keenable_search` | 用 Keenable 搜索网页、抓取页面内容 | [keenable.ai](https://keenable.ai) 免 key 公共接口 |
| `short_video_pipeline` | 短视频流水线：选题→脚本→分镜→生成→字幕→合成交付 | [anbeime/skill](https://github.com/anbeime/skill)（CC BY-NC 4.0）方法论改写 |
| `viral_video_copywriting` | 口播文案：开头钩子、口播稿、标题封面、发布文案 | 同上 |
| `ecommerce_copywriter` | 电商文案：卖点、标题、详情页、主图配文 | 同上 |
| `product_video_creator` | 带货视频：痛点钩子→演示分镜→生成→发布文案 | 同上 |
| `wechat_xhs_content` | 公众号文章与小红书图文稿件生成（不自动发布） | 同上 |

## Connectors（`connectors/`）

- `custom.keenable`：Keenable 搜索连接器，含调用脚本 `bin/keenable.py`，无需 API key。
- `custom.concat`：Concat 本地视频编辑连接器说明。

## Tools（`tools/`）

- `tools/concat/concat-mcp.sh`：Concat 无头 MCP 启动脚本（软件渲染环境变量）。
- `tools/concat/mcp_call.py`：Concat MCP 调用客户端。

## 没放进来的

- Concat 程序本体（143MB）和上游仓库克隆（168MB）：体积太大，且上游仓库本身就是来源，需要时按上面链接重新下载即可。
- 未安装的仓库（Scrapling、MuseAi-Skills 存档等）不在此列。

## 说明

这里是备份快照。Muse 实际运行的是本机 `~/workspace/custom-skills/` 和 `~/workspace/custom-connectors/` 里的版本；改了工具后需要重新同步到本仓库。
