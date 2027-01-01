# 循环系统学习实验室 2.0

面向临床医学学习者的中文互动网页。按人民卫生出版社《内科学》第10版（ISBN 9787117365710）循环系统公开目录编排，内容为原创导学，不是教材复制。

## 使用
- 下载 `index.html`，使用浏览器打开，所有教学交互均可离线运行，不需要 API、账号或模型额度。
- 若仓库开启 GitHub Pages，发布 `main` 分支根目录即可直接在浏览器使用。请先确认仓库及网站的公开范围。

## 内容
- 15章中文导学与自测
- 原创简化 3D 心脏解剖、14步血液循环
- 24种血流动力学预设与左室压力–容积环
- 原创合成12导联心电图：11种节律与盲测
- 心肾联动、RAAS与5类药物机制的简化互动

## 修改与重新构建
Python 3，无第三方依赖：

```sh
python3 build.py
python3 integrate.py
cp dist/index.html index.html
```

自测进度保存在当前浏览器，不会同步到 GitHub。所有模拟仅用于教学，不可用于诊断、治疗、真实临床参数估计。血流动力学模型仅模拟左心室，其他模块为独立的简化教学示意。

## 致谢与许可
压力–容积环模块基于 [CardioMechanics](https://github.com/torsades-de-pointes/cardiomechanics)（commit 07d00b7），保留原 MIT 许可及其上游署名，见 `LICENSE-CardioMechanics.txt` 和 `upstream/LICENSE`。其他模块为原创的教学示意，并未复制其他项目的受限素材。
