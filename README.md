# GEI Migration Test Repository

此 Repository 用於測試 GitHub Enterprise Importer (GEI) 遷移驗證。

## 測試項目清單

### ✅ 預期會遷移的項目
| 項目 | 驗證方式 |
|------|----------|
| Git source (commits, branches, tags) | 檢查 git log, branches, tags |
| Issues (含 labels, assignees, comments) | 檢查 Issues tab |
| Pull Requests (含 reviews, comments) | 檢查 PR tab |
| Releases (含 release notes) | 檢查 Releases tab |
| Branch Protection Rules (部分) | 檢查 Settings > Branches |
| Milestones | 檢查 Issues > Milestones |
| Repository Topics | 檢查 repo About section |

### ❌ 預期不會遷移的項目
| 項目 | 驗證方式 |
|------|----------|
| GitHub Actions Secrets/Variables | 檢查 Settings > Secrets |
| GitHub Actions Workflow Run History | 檢查 Actions tab |
| Git LFS Objects | 檢查 LFS 追蹤的檔案 |
| Webhooks | 檢查 Settings > Webhooks |
| Deploy Keys | 檢查 Settings > Deploy keys |
| GitHub Pages 設定 | 檢查 Settings > Pages |
| Environments | 檢查 Settings > Environments |
| Repository Rulesets | 檢查 Settings > Rules |
| Stars / Watchers / Forks 數量 | 檢查 repo 首頁 |
| Discussions | 檢查 Discussions tab |

### ⚠️ 部分遷移 / 需注意
| 項目 | 說明 |
|------|------|
| Branch Protection - 特定 actor bypass | 不會遷移 |
| User mentions (@user) | 保留原始 username，不會更新 |
| CODEOWNERS team references | 不會自動更新 @org/team 引用 |
| Commit 作者對應 | 會變成 mannequin，需手動 reclaim |
