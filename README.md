# v8-pub-compute · 纯公开行情计算仓

GitHub Free 公开仓：标准 GitHub-hosted runner **完全免费、不扣私有仓 $12 / 2000 分钟额度**。

## 安全红线（已落实）
- 本仓**零自定义 Secrets**（仅用内置 `GITHUB_TOKEN` 写本仓），零 ima 快照、零最终推荐/持仓、零交接档、零私有 raw_data。
- 禁用 self-hosted runner、禁用 `pull_request` / `pull_request_target` / `workflow_run` 触发；所有 job 加 `if: github.actor == 'ah-quant999'`。
- 仅产出公开行情/技术指标 `data/*.js`；由私有仓 `v8_pub_data_sync.yml` 从本仓 raw 主动拉取并部署到口令墙后的私有站。

## 链路
- `pub_cache_buster.yml`：公开数据缓存戳对齐（每 15 分）
- `pub_invest_avoid.yml`：避雷针
- `pub_sector_news.yml`：板块催化标注
- `pub_sector_tech.yml`：板块技术研判
