# Лабораторная работа № 11 — CI/CD
# Кайгородцев Матвей ИТ-1,2-2024

Python-сервер работает на порту `8000`. GitHub Actions проверяет код и публикует Docker-образ. Argo CD отслеживает ветку `release` и обновляет приложение в Kubernetes.

## Запуск

Из папки лабораторной при запущенном Docker Desktop:

```bash
minikube start -p lab11 --driver=docker --container-runtime=containerd --keep-context
minikube -p lab11 image build -t devops-psu:local ./server
kubectl --context=lab11 apply -f server-k8s-manifests/namespace.yml
kubectl --context=lab11 apply -f server-k8s-manifests/devops-psu.yml
kubectl --context=lab11 -n devops-psu rollout status deployment/devops-psu
kubectl --context=lab11 -n devops-psu port-forward svc/service-devops 12345:12345
```

Пока проброс порта работает, приложение доступно по адресу <http://localhost:12345/>.

## Что сделано

### Непрерывная интеграция

Workflow `cicd.yml` запускается при push в `dev` и при обновлении Pull Request в `main`. После линтинга и двух юнит-тестов отдельное задание собирает Docker-образ и проверяет ответ контейнера по HTTP. Результаты pytest сохраняются в артефакт GitHub Actions.

### Публикация образа

Workflow `release.yml` собирает и публикует образ `devops-psu:latest` в Docker Hub при изменении приложения в `main`. Для входа используются Actions Secrets `DOCKER_USERNAME` и `DOCKER_TOKEN`. После публикации workflow записывает digest собранного образа и идентификатор релиза в манифест ветки `release`.

### Развёртывание в Kubernetes

В namespace `devops-psu` настроены Deployment и Service. Сервис принимает трафик на порту `12345` и направляет его на HTTP-порт контейнера `8000`. На macOS доступ к сервису проверяется через `kubectl port-forward`.

### Синхронизация в Argo CD

Манифест `argocd/application.yml` описывает приложение `devops-psu` с автоматической синхронизацией из каталога `server-k8s-manifests` ветки `release`. Для просмотра интерфейса Argo CD в отдельном терминале:

```bash
kubectl --context=lab11 -n argocd port-forward svc/argocd-server 8080:443
```

Интерфейс доступен по адресу <https://localhost:8080/>. Для проверки обновления нужно изменить `Hello, v1` на `Hello, v2` в ветке `dev`, дождаться успешного CI и слить Pull Request. После публикации образа и синхронизации Argo CD браузер должен показать `Hello, v2`.

<!-- Скриншоты будут добавлены после проверки. -->
