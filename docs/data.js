const PROJECT = {
  title: "成长实践项目记录",
  subtitle: "从小学到高中 · 2016 — 2024",
  intro: "从游戏开发到编程工具，再到科创实践，这里收录了我从小学开始至今学习实践项目的简介与时间记录。每份记录都可以点开查看详细介绍页面。",
  tags: ["Scratch", "Unity", "Cinema 4D", "Python", "科创实践","嵌入式开发","What's Next?"],
  sort: "asc"
};

const PROJECTS = [
  {
    date: "2016-01-01",
    label: "四年级",
    title: "自制 Scratch 小游戏",
    category: "游戏开发 · Scratch 3",
    text: "小学时期断续制作的“皇室战争”风格策略小游戏，包含推塔、招兵与技能设计。这是留存项目中的最早游戏作品。",
    path: "./projects/scratch-game/index.html",
    thumbnail: "./projects/scratch-game/media/thumbnail.png"
  },
  {
    date: "2017-01-01",
    label: "五年级 · 修改于 2020-04-17",
    title: "自制 Unity「弹一弹」小游戏复刻",
    category: "游戏开发 · Unity / Photoshop",
    text: "参考微信小游戏「弹一弹」，自学 Unity，在一个周末内完成可游玩的主体逻辑，并打包了安卓版本。",
    path: "./projects/unity-bounce/index.html",
    thumbnail: "./projects/unity-bounce/media/thumbnail.png"
  },
  {
    date: "2020-02-14",
    label: "初二 · 2020-02-14",
    title: "C4D 双足机器人建模动画",
    category: "三维建模 · Cinema 4D",
    text: "学习 Cinema 4D 制作双足机器人，完成材质、骨骼绑定和动画，并保留源文件、渲染图与导出视频。",
    path: "./projects/biped-robot/index.html",
    thumbnail: "./projects/biped-robot/media/robot2.jpg"
  },
  {
    date: "2020-03-10",
    label: "初二 · 演示视频录制于 2020-03-10",
    title: "Unity 小游戏练习与演示",
    category: "游戏开发 · Unity",
    text: "收录两个练手作品：参照教学流程制作的 Flappy Bird 复刻，以及使用开源素材练习的 2D 横版平台跳跃游戏。",
    path: "./projects/unity-demos/index.html",
    thumbnail: "./projects/unity-demos/media/thumbnail.png"
  },
  {
    date: "2020-06-14",
    label: "初二 · 2020-06-14",
    title: "Unity 俯视角射击游戏",
    category: "游戏开发 · Unity / Photoshop",
    text: "独立制作的 2D 俯视角射击游戏，拥有完整游戏逻辑、自行设计的贴图和简易特效。",
    path: "./projects/topdown-shooter/index.html",
    thumbnail: "./projects/topdown-shooter/media/thumbnail.png"
  },
  {
    date: "2021-06-24",
    label: "初三 · 2021-06-24 · 结项于 2021-06-28",
    title: "circuit drawer v2 电路图绘制工具",
    category: "软件开发 · Python / Tkinter",
    text: "为初中物理电路图绘制设计的轻量工具，可自定义添加电阻、电表等元件，并一键复制以便编辑。",
    path: "./projects/circuit-drawer/index.html",
    thumbnail: "./projects/circuit-drawer/media/thumbnail.png"
  },
  {
    date: "2021-06-27",
    label: "初三 · 2021-06-27",
    title: "自制收音机 · NDW-183",
    category: "电子制作 · FM 调频",
    text: "从散件开始焊接、装配和调台，花了约六小时，最终收到了 12 个广播电台。",
    path: "./projects/diy-radio/index.html",
    thumbnail: "./projects/diy-radio/media/9.jpg"
  },
  {
    date: "2021-07-10",
    label: "初三 · 2021-07-10",
    title: "音乐频谱蓝牙音箱",
    category: "电子制作 · 蓝牙音频",
    text: "逐个焊接并测试 96 颗 LED，装好双喇叭和亚克力外壳，让频谱灯跟着音乐跳动。",
    path: "./projects/bluetooth-speaker/index.html",
    thumbnail: "./projects/bluetooth-speaker/media/9.jpg"
  },
  {
    date: "初三 · 2021-07-11",
    label: "2021 年 7 月 · 7 月 11 日首次发布",
    title: "可编程指尖陀螺 · TJ-56-271",
    category: "嵌入式开发 · POV 旋转显示",
    text: "用霍尔元件检测转速，控制 24 颗 LED 依次闪烁，利用视觉暂留在旋转中显示文字和图案。",
    path: "./projects/programmable-spinner/index.html",
    thumbnail: "./projects/programmable-spinner/media/poster.jpg"
  },
  {
    date: "2021-12-01",
    label: "高一 · 2021-09 — 2021-12 · 论文提交于 2022-01-18",
    title: "基于AI识别的听障人士声音提示器",
    category: "科创实践 · Wonderbits / Python / 百度 AI",
    text: "因为爷爷耳朵不好、从身后叫他总是听不见，还常被奶奶责备，我用 Python + 百度 AI 语音识别 + 豌豆拼 Wonderbits 做了一套肩背部振动提示装置：背对说话人时，识别到预设关键词就振动，像“被人拍了一下肩膀”。参加了青创赛并完成论文，实测 27 次中 26 次正确振动，最终未获奖。",
    path: "./projects/youth-innovation/index.html",
    thumbnail: "./projects/youth-innovation/media/thumbnail.jpg"
  },
  {
    date: "2022-09-01",
    label: "2022 年 · 高二 · 约数周",
    title: "办公室-教室通信系统",
    category: "通信系统 · FTP 服务器 / Python",
    text: "用学校已有的文件服务器当消息中间件：老师在办公室把通知写进服务器，教室电脑每隔几秒轮询，发现新内容就弹窗响铃，免去老师来回跑腿。",
    path: "./projects/office-classroom-comms/index.html",
    thumbnail: "./projects/office-classroom-comms/media/thumbnail.jpg"
  },

  {
    date: "2024-10-01",
    label: "大一 · 2024-10-01 至 10-04",
    title: "UNIKi 2.4G 遥控赛车",
    category: "电子制作 · 无线遥控",
    text: "国庆假期用四天装配并调试一辆裸机赛车。拆车前留下了十张照片和两段试车视频。",
    path: "./projects/rc-car/index.html",
    thumbnail: "./projects/rc-car/media/poster2.jpg"
  },
  {
    date: "2026-12-20",
    label: "大三 · 2026.10 — 2026.12 · 历时约 3 个月",
    title: "桌面 AI 机器人",
    category: "硬件制作 · ESP32 / 语音交互",
    text: "为外公解闷而做的桌面 AI 机器人：从元器件选型、金属框架与履带行走机构，到电路组装、固件烧录与语音对话测试，完整记录了从构思到成品的三个月。",
    path: "./projects/desktop-ai-robot/index.html",
    thumbnail: "./projects/desktop-ai-robot/media/thumbnail.jpg"
  }
];