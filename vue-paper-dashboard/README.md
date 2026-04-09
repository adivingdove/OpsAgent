# Vue Paper Dashboard

> 基于 Paper Dashboard UI 模板 + Vue Router 的管理后台面板

本项目是 [Paper Dashboard](https://www.creative-tim.com/product/paper-dashboard) 的 Vue.js 版本，使用 Vue 2 + Vue Router 构建，提供了开箱即用的管理后台界面，包含仪表盘、用户管理、表格、通知、图标等常用页面。

## 项目概览

### 技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| Vue.js | 2.7.14 | 前端框架 |
| Vue Router | 3.0.1 | 路由管理 |
| Bootstrap | 4.6.2 | UI 样式 |
| Chartist | 0.11.0 | 图表组件 |
| Sass | 1.56.2 | CSS 预处理 |
| Nginx | stable-alpine | 生产环境 Web 服务器 |

### 项目结构

```
vue-paper-dashboard/
├── src/
│   ├── assets/            # 静态资源（图片、字体、样式）
│   ├── components/        # 通用组件（Card、Button、Table、Sidebar 等）
│   ├── layout/            # 布局组件（DashboardLayout、TopNavbar、Footer）
│   ├── pages/             # 页面组件（Dashboard、UserProfile、TableList 等）
│   ├── plugins/           # 插件（全局组件注册、全局指令）
│   ├── router/            # 路由配置
│   ├── App.vue            # 根组件
│   └── main.js            # 入口文件
├── public/                # 公共静态文件
├── k8s/                   # Kubernetes 部署配置
│   ├── namespace.yaml     # 命名空间
│   ├── deployment.yaml    # Deployment 配置
│   └── service.yaml       # Service 配置
├── Dockerfile             # Docker 多阶段构建文件
├── package.json
└── vue.config.js
```

## 变更记录

以下是相对于原始项目新增和修改的内容：

### 修改的文件

- **Dockerfile** — 重写为多阶段构建：
  - 第一阶段：使用 `node:lts-alpine` 执行 `npm install` 和 `npm run build`，生成生产环境静态文件
  - 第二阶段：使用 `nginx:stable-alpine` 托管构建产物，监听 **8002** 端口
  - 配置了 `try_files` 以支持 Vue Router 的 History 模式

### 新增的文件

- **k8s/namespace.yaml** — 创建 `vue-paper-dashboard` 命名空间，实现资源隔离
- **k8s/deployment.yaml** — Deployment 配置：
  - 2 个副本（replicas: 2）
  - 使用本地镜像（`imagePullPolicy: Never`）
  - 设置了资源限制（CPU: 50m~100m，内存: 64Mi~128Mi）
- **k8s/service.yaml** — NodePort Service 配置：
  - 集群内端口：8002
  - 对外暴露端口：30080

## 启动方式

### 方式一：本地开发

```bash
# 安装依赖
npm install

# 启动开发服务器（热更新，默认 localhost:8080）
npm run dev

# 生产构建
npm run build

# 代码检查
npm run lint
```

### 方式二：Docker 容器

```bash
# 构建镜像
docker build -t vue-paper-dashboard .

# 运行容器（对外暴露 8002 端口）
docker run -d -p 8002:8002 --name vue-paper-dashboard vue-paper-dashboard

# 访问
# http://localhost:8002
```

停止和清理：

```bash
docker stop vue-paper-dashboard
docker rm vue-paper-dashboard
```

### 方式三：Kubernetes 集群（OrbStack）

前提条件：本地已安装 OrbStack 并启用 Kubernetes。

```bash
# 1. 先构建 Docker 镜像（K8s 会使用本地镜像）
docker build -t vue-paper-dashboard .

# 2. 创建命名空间
kubectl apply -f k8s/namespace.yaml

# 3. 部署应用和服务
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

# 4. 等待 Pod 就绪
kubectl wait --for=condition=ready pod -l app=vue-paper-dashboard -n vue-paper-dashboard --timeout=120s

# 5. 查看部署状态
kubectl get all -n vue-paper-dashboard

# 访问
# http://localhost:30080
```

停止和清理：

```bash
kubectl delete -f k8s/service.yaml
kubectl delete -f k8s/deployment.yaml
kubectl delete -f k8s/namespace.yaml
```

## 访问地址汇总

| 启动方式 | 访问地址 |
|----------|----------|
| 本地开发 | http://localhost:8080 |
| Docker | http://localhost:8002 |
| Kubernetes | http://localhost:30080 |

## 运行情况展示

### Docker 镜像

```
REPOSITORY            TAG       SIZE
vue-paper-dashboard   latest    65.7MB
```

采用多阶段构建后，最终镜像仅 **65.7MB**（基于 nginx:stable-alpine），远小于包含 node_modules 的开发镜像。

### Kubernetes 集群状态

**Pod 运行状态：**

```
NAME                                   READY   STATUS    RESTARTS   AGE     IP               NODE
vue-paper-dashboard-7556f658dc-bz5t8   1/1     Running   0          5d22h   192.168.194.26   orbstack
vue-paper-dashboard-7556f658dc-d8tf9   1/1     Running   0          5d22h   192.168.194.25   orbstack
```

**Deployment 状态：**

```
NAME                  READY   UP-TO-DATE   AVAILABLE   AGE
vue-paper-dashboard   2/2     2            2           5d22h
```

**Service 状态：**

```
NAME                  TYPE       CLUSTER-IP        EXTERNAL-IP   PORT(S)          AGE
vue-paper-dashboard   NodePort   192.168.194.227   <none>        8002:30080/TCP   5d22h
```

**访问验证：**

```
Docker    (localhost:8002)  → HTTP 200 ✅
K8s       (localhost:30080) → HTTP 200 ✅
```

2 个 Pod 副本持续运行，零重启，服务稳定。

### 运行架构图

```
                        ┌─────────────────────────────────────────┐
                        │        OrbStack Kubernetes 集群          │
                        │                                         │
  用户浏览器             │   ┌───────────────────────────────────┐ │
      │                 │   │    Namespace: vue-paper-dashboard  │ │
      │                 │   │                                   │ │
      ├──:8002──► Docker Container (Nginx)                      │ │
      │                 │   │                                   │ │
      │                 │   │  ┌─────────────┐                  │ │
      │                 │   │  │ Service      │                  │ │
      └──:30080──►──────┼───┼─►│ NodePort    │                  │ │
                        │   │  │ 30080→8002  │                  │ │
                        │   │  └──────┬──────┘                  │ │
                        │   │         │                         │ │
                        │   │    ┌────┴────┐                    │ │
                        │   │    │         │                    │ │
                        │   │ ┌──▼──┐   ┌──▼──┐                │ │
                        │   │ │ Pod │   │ Pod │                │ │
                        │   │ │Nginx│   │Nginx│                │ │
                        │   │ │:8002│   │:8002│                │ │
                        │   │ └─────┘   └─────┘                │ │
                        │   │                                   │ │
                        │   └───────────────────────────────────┘ │
                        └─────────────────────────────────────────┘
```

## 扩展开发指南

### 扩容副本数

修改 `k8s/deployment.yaml` 中的 `replicas` 字段后重新应用：

```bash
# 直接命令行扩容到 4 个副本
kubectl scale deployment vue-paper-dashboard -n vue-paper-dashboard --replicas=4

# 查看扩容结果
kubectl get pods -n vue-paper-dashboard
```

### 滚动更新

修改代码后重新构建镜像并触发滚动更新：

```bash
# 1. 重新构建镜像
docker build -t vue-paper-dashboard .

# 2. 触发滚动更新（通过重启）
kubectl rollout restart deployment/vue-paper-dashboard -n vue-paper-dashboard

# 3. 观察更新过程
kubectl rollout status deployment/vue-paper-dashboard -n vue-paper-dashboard
```

### 切换为 LoadBalancer 类型

OrbStack 支持 LoadBalancer，可修改 `k8s/service.yaml`：

```yaml
spec:
  type: LoadBalancer    # 将 NodePort 改为 LoadBalancer
  selector:
    app: vue-paper-dashboard
  ports:
    - protocol: TCP
      port: 8002
      targetPort: 8002
      # 移除 nodePort 字段
```

应用后通过 `kubectl get svc -n vue-paper-dashboard` 查看分配的 EXTERNAL-IP。

### 添加健康检查

在 `k8s/deployment.yaml` 的容器配置中添加：

```yaml
containers:
  - name: vue-paper-dashboard
    image: vue-paper-dashboard:latest
    # ...existing config...
    livenessProbe:
      httpGet:
        path: /
        port: 8002
      initialDelaySeconds: 5
      periodSeconds: 10
    readinessProbe:
      httpGet:
        path: /
        port: 8002
      initialDelaySeconds: 3
      periodSeconds: 5
```

### 添加 Ingress（域名访问）

创建 `k8s/ingress.yaml` 实现域名路由：

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: vue-paper-dashboard
  namespace: vue-paper-dashboard
spec:
  rules:
    - host: dashboard.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: vue-paper-dashboard
                port:
                  number: 8002
```

然后在 `/etc/hosts` 中添加 `127.0.0.1 dashboard.local` 即可通过 `http://dashboard.local` 访问。

### 添加新页面

1. 在 `src/pages/` 下创建新的 `.vue` 组件
2. 在 `src/router/routes.js` 中注册路由
3. 在 `src/components/SidebarPlugin/` 中添加侧边栏菜单项
4. 重新构建镜像并部署

## License

[MIT](https://github.com/creativetimofficial/vue-paper-dashboard/blob/master/LICENSE.md)
