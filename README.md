# 🧠 Task Manager API

## 📌 Descrição

A **Task Manager API** é uma aplicação simples para gerenciamento de tarefas, desenvolvida como parte da modernização do fluxo de desenvolvimento da empresa fictícia *TechNova Solutions*.

O sistema permite:

* Criar tarefas
* Listar tarefas
* Atualizar tarefas
* Deletar tarefas

O principal objetivo do projeto é aplicar boas práticas de versionamento com Git, utilizando um fluxo profissional de desenvolvimento.

---

## 🚀 Tecnologias Utilizadas

* Python
* Flask
* Git e GitHub

---

## ⚙️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/task-manager-api.git
cd task-manager-api
```

### 2. Criar ambiente virtual (opcional, recomendado)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Executar a aplicação

```bash
python src/app.py
```

A API estará disponível em:

```
http://127.0.0.1:5000
```

---

## 📡 Endpoints da API

### Criar tarefa

```
POST /tasks
```

Body:

```json
{
  "title": "Estudar Git"
}
```

---

### Listar tarefas

```
GET /tasks
```

---

### Atualizar tarefa

```
PUT /tasks/{id}
```

---

### Deletar tarefa

```
DELETE /tasks/{id}
```

---

## 🌿 Estratégia de Branches

O projeto segue um modelo baseado em Git Flow simplificado:

* **main** → versão em produção
* **develop** → integração de funcionalidades
* **feature/** → desenvolvimento de novas funcionalidades
* **hotfix/** → correções urgentes em produção

---

## 🔄 Fluxo de Desenvolvimento

1. Criar uma branch a partir de `develop`:

```
git checkout develop
git checkout -b feature/nome-da-feature
```

2. Desenvolver a funcionalidade e realizar commits padronizados

3. Enviar a branch:

```
git push origin feature/nome-da-feature
```

4. Abrir Pull Request para `develop`

5. Após revisão, realizar merge

6. Para uma nova release:

```
git checkout main
git merge develop
git tag v1.0.0
git push origin main --tags
```

---

## ✍️ Padrão de Commits

O projeto segue o padrão de commits semânticos:

* `feat:` nova funcionalidade
* `fix:` correção de bug
* `docs:` documentação
* `refactor:` melhoria de código

Exemplos:

```
feat: adiciona criação de tarefas
fix: corrige erro ao deletar tarefa
docs: atualiza README
```

---

## 🏷 Versionamento

Utilizamos versionamento semântico:

* **v1.0.0** → primeira versão estável
* **v1.1.0** → adição de novas funcionalidades
* **v1.1.1** → correções de bugs

---

## 📁 Estrutura do Projeto

```
src/
├── app.py        # Inicialização da aplicação
├── routes.py     # Definição das rotas
└── models.py     # Lógica e dados em memória
```

---

## 🐛 Correções Urgentes (Hotfix)

Em caso de erro em produção:

```
git checkout main
git checkout -b hotfix/nome-do-bug
```

Após correção:

```
git commit -m "fix: descrição do problema"
git checkout main
git merge hotfix/nome-do-bug
git checkout develop
git merge hotfix/nome-do-bug
```

---

## 🤝 Contribuição

1. Criar branch a partir de `develop`
2. Seguir o padrão de commits
3. Abrir Pull Request
4. Aguardar revisão

---

## 📄 Licença

Este projeto é apenas para fins educacionais.
