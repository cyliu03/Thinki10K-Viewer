# Thingi10K STL Web Viewer

基于 Web 的 STL 模型 3D 查看器，支持浏览和预览 Thingi10K 数据集的 3D 模型。

## 功能特点

- 🌐 基于 Web 的 3D 查看器，使用 Three.js 渲染
- 📂 支持分类浏览：按大小、几何形状等分类
- 🔍 搜索和筛选功能
- 🎨 双面渲染，支持线框模式
- 🔄 自动旋转和模型居中显示

## 快速开始

### 安装依赖

```bash
pip install flask numpy numpy-stl
```

### 启动服务器

```bash
cd web_viewer
python server.py
```

### 访问应用

在浏览器中打开：http://localhost:5001

## 项目结构

```
Thinki10K/
├── web_viewer/              # Web 查看器
│   ├── server.py           # Flask 后端服务器
│   ├── templates/          # HTML 模板
│   │   └── index.html
│   └── static/             # 静态资源
│       ├── js/
│       │   └── app.js      # Three.js 前端应用
│       └── css/
│           └── style.css   # 样式文件
├── stl_models/             # STL 模型文件目录
└── generate_diverse_models.py  # 几何模型生成脚本
```

## 分类说明

| 分类 | 描述 | 数量 |
|------|------|------|
| 全部 | 所有 STL 模型 | ~10000 |
| 几何图形 🔷 | 基础几何形状（球体、立方体、圆柱等） | 119 |
| 超小型 📌 | < 0.1 MB | ~2500 |
| 小型 📦 | 0.1 - 1 MB | ~4100 |
| 中型 📪 | 1 - 5 MB | ~2000 |
| 大型 🚚 | > 5 MB | ~1400 |

## 生成几何模型

运行以下脚本生成 120+ 个不同的几何形状模型：

```bash
python generate_diverse_models.py
```

生成的模型包括：
- 球体、椭球体、蛋形、心形
- 立方体、长方体
- 圆柱体、圆锥体、圆台
- 圆环、多面体（四面体、八面体、二十面体）
- 棱柱、棱锥
- 星形、扭曲棱柱
- 曲面（鞍形、波浪形、山脉）
- 花瓶、篮子、花朵
- DNA 螺旋、弹簧、楼梯
- 齿轮、蜂窝、魔方
- 等共 119 个模型

## API 接口

| 端点 | 描述 |
|------|------|
| `GET /api/categories` | 获取所有分类及模型数量 |
| `GET /api/models` | 获取所有模型列表 |
| `GET /api/models/<category>` | 获取指定分类的模型列表 |
| `GET /api/model/<filename>` | 获取单个 STL 文件 |
| `GET /api/stats` | 获取统计信息 |

## 技术栈

- **后端**: Flask (Python)
- **前端**: Three.js (JavaScript ES6 Modules)
- **3D 格式**: STL (Stereolithography)
- **依赖库**: numpy, numpy-stl

## 许可证

MIT License

## 致谢

- STL 模型来自 [Thingi10K](https://ten-things.github.io/) 数据集
- 使用 [Three.js](https://threejs.org/) 进行 3D 渲染
