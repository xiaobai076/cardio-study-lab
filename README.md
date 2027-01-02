# 🫀 循环系统学习实验室 2.1 | Cardio Study Lab 中文版

**内科学循环系统太难、血流动力学绕不明白、心电图看不懂？** 这是一个面向临床医学本科生、期末复习和西医综合基础回顾的中文互动学习网页。把心脏结构、血流路线、心动周期、疾病机制和药理联系起来，而不是只背结论。

## [🚀 直接开始学习（免费网页版）](https://xiaobai076.github.io/cardio-study-lab/)

手机、平板、电脑浏览器均可使用。无需登录，无需安装 Python，无需 API Key，不消耗 AI 模型额度。

- **中文**：按人卫版《内科学》第10版循环系统章节顺序导学，不必先读英文模拟器。
- **互动**：旋转、点选、播放动画、调整参数，预测后看结果。
- **离线**：[下载完整 HTML](https://raw.githubusercontent.com/xiaobai076/cardio-study-lab/main/index.html) 后用浏览器打开即可运行。若链接显示源码，请从仓库 `index.html` 页选择下载原始文件。
- **自测**：每章闭卷回忆，心电图遮答案练习，浏览器本地保存自评进度。

## 2.1 更新：心脏三维解剖精修

重建连续心肌外观、四腔剖面、两侧流出道、瓣膜及大血管连接；可一键追踪左室射血和右室射血路线。左室显示较厚的肌壁，右室为前方较薄的腔室。仍为原创教学示意，并非医学影像重建。

## 我该从哪个模块开始？

| 期末复习遇到的问题 | 对应模块 | 可以做什么 |
| --- | --- | --- |
| 肺循环、体循环和心脏瓣膜的位置分不清 | 心脏与循环 | 旋转 3D 心脏剖面与连续心肌外观、点选 16 个结构，追踪左室流出道→主动脉瓣→主动脉及右室流出道→肺动脉，播放 14 步血液循环 |
| 前负荷、后负荷、收缩力、射血分数怎么联系？ | 血流动力学 | 调整参数，对比左心室压力–容积环（PV loop）、心输出量与射血分数 |
| 心衰、高血压、二尖瓣狭窄和主动脉瓣反流为什么有不同表现？ | 章节导学 + 病例预设 | 15 章导学、24 种血流动力学预设，比较疾病前后的机制变化 |
| 房颤、早搏、房室传导阻滞、室速怎么识别？ | 心电图 | 12 导联合成心电图、14 种节律、6 秒 II 导联节律条和盲测；基础判读、心率/电轴互动、形态辨析、14 道原创闯关题 |
| 心衰为何水钠潴留？利尿剂、ACEI/ARB 为什么起作用？ | 心肾机制 | 比较正常、左心衰、右心衰、高血压状态，查看 RAAS、交感神经和 5 类用药方向 |

> 建议学习路径：先看心脏解剖与肺/体循环，再看心动周期和压力–容积环，最后进入心力衰竭、心律失常、冠心病、高血压和瓣膜病。每次先预测变化，再操作，最后闭卷解释。

## 适用范围

- 临床医学、护理及其他医学相关专业的基础机制学习、内科学循环系统期末复习。
- 生理学循环生理、病理生理学心功能不全、诊断学心电图、西综相关基础回顾。
- 免费的中文心血管交互学习资源，不是完整教材、题库、押题工具或临床软件。

## 常见问题

**可以离线使用吗？** 可以。完整网页为单个 HTML 文件；下载后无需联网即可运行交互模块。自评进度存于当前浏览器，不会同步到 GitHub。

**支持哪些心律失常？** 正常窦性节律、心房颤动、2:1 心房扑动、室性期前收缩、Ⅰ度房室传导阻滞、Ⅱ度Ⅰ型与Ⅱ型房室传导阻滞、Ⅲ度房室传导阻滞、单形性室性心动过速、心室颤动、窄 QRS 室上性心动过速。均为合成示意波形。

**能代替教材、心电图报告或临床指南吗？** 不能。解剖为简化示意，心电图是合成信号，血流动力学为固定心率的单左室模型，心肾模块是机制方向推演，五个实验相互独立。不应用于真实患者诊断、治疗、处方、剂量或预后判断。

**哪里可以反馈错误？** 欢迎在 [Issues](https://github.com/xiaobai076/cardio-study-lab/issues) 提交具体章节、预设名称、问题描述及参考来源。请不要上传患者资料。

## 修改与重新构建

Python 3，无第三方依赖：

```sh
python3 build.py
python3 integrate.py
cp dist/index.html index.html
```

## 来源与版权说明

- **教材参考**：[人民卫生出版社《内科学》第10版](https://medu.pmph.com/readdetail/todetail.action?id=32493)，ISBN 9787117365710（2024）。项目仅参照公开章节顺序，教学说明、机制图和自测为原创内容，未复制教材正文、教材插图或配套题库。与出版社、教材作者及医疗机构无官方隶属或背书关系。
- **血流动力学**：基于 [CardioMechanics](https://github.com/torsades-de-pointes/cardiomechanics/tree/07d00b7) 的 MIT 许可代码和原始物理模型；其上游为 [pressure-volume-loops](https://github.com/nickmmark/pressure-volume-loops)（Nick Mark MD）。原始版权与许可全文保留于 [LICENSE-CardioMechanics.txt](LICENSE-CardioMechanics.txt)、`upstream/LICENSE` 及离线 HTML 的许可区。
- **其他模块**：心脏结构、循环动画、心电图与心肾药理模型为独立绘制或程序生成的简化教学示意；参考来源见各模块，不含真实患者心电图、医学影像、商业 3D 素材或教材图片。
- 公开项目可免费在线学习及下载离线学习版。第三方组件仍适用各自许可证；未另外声明许可证的原创内容不因公开仓库自动获得无限制商业再利用许可。

**仅供教学与学习，不用于诊疗。** 发现医学内容或版权问题，欢迎通过 GitHub Issues 提醒维护者核实与修正。

---

**English summary:** Cardio Study Lab is a free Chinese-language interactive cardiovascular education web app for medical students. It includes simplified 3D cardiac anatomy, systemic and pulmonary circulation, left-ventricular pressure-volume loops, synthetic 12-lead ECG rhythm practice, and cardiorenal/RAAS mechanisms. It supports offline browser use. Educational simulation only, not a clinical decision support tool.

[Online demo](https://xiaobai076.github.io/cardio-study-lab/) · [Project summary for AI and text readers](llms.txt)

### v2.2 心电图学习路径

新增 P/PR/QRS/ST/T/QT 点选、心率与 RR 大小格计算、额面电轴投影实验，增加窦速/窦缓/房早三种节律，还包括束支阻滞、心室肥厚、预激、ST-T/Q 波以及相邻导联定位的原创教学示意。闭卷题采用原创案例并随机排序。教学结构参考微信公众号「医考之声」[关于心电图，最全的总结！](https://mp.weixin.qq.com/s/mV5Sq8osK26-gt86RrbOfw)，未转载原文、口诀或配图；医学表述按模块所链接的 AHA/ACC/HRS 和 ESC 指南核对。所有波形为合成教学图，不代表患者数据，不应用于临床诊断。

> 作者：桂楚晓白（临床医学大四）· 博客 https://xiaobai076.github.io/ · X @xiaobai1573
