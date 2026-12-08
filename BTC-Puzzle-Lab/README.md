# BTC Puzzle Lab

独立子目录：`/BTC-Puzzle-Lab/`，不修改现有 AI 空投工作室业务代码。

## 当前功能
- 中文静态监控面板
- 浏览器 WebGPU 能力检测
- 合成整数运算基准测试
- 测试运行日志与进度
- privatekeys.pw 官方页面入口
- 明确标记尚未接入的实时谜题数据和云端 GPU 心跳

## 安全与准确性
当前版本不生成、枚举、验证、导出或保存真实钱包私钥。基准测试只处理合成数据，不代表 secp256k1 私钥搜索性能。谜题余额和解决状态不会使用未经验证的数据伪装实时值。

## 部署
GitHub Pages workflow 会尝试将此目录部署为静态站点。首次部署可能要求在仓库 Settings > Pages 中将 Source 设为 GitHub Actions。
