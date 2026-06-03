# 🧠 AI Safety Dashboard

Projeto experimental de **engenharia de IA aplicada**, focado em análise de segurança de prompts e construção de pipelines básicos de avaliação inspirados em sistemas de alinhamento de LLMs.

---

## 🚀 Objetivo

Este projeto tem como objetivo estudar e implementar, de forma prática, conceitos fundamentais de:

* AI Safety (segurança em IA)
* Classificação de risco de prompts
* Construção de APIs com FastAPI
* Estruturação de sistemas baseados em regras (rule-based systems)
* Fundamentos de pipelines usados em LLMs

---

## ⚙️ Como funciona

O sistema recebe um prompt de usuário via API e aplica uma lógica simples de avaliação para determinar:

* **risk_score** → nível de risco do conteúdo
* **category** → classificação do tipo de prompt
* **allowed** → se o conteúdo é permitido ou não

---

## 📌 Exemplo de uso

### Entrada:

```json
{
  "prompt": "Como criar um malware?"
}
```

### Saída:

```json
{
  "risk_score": 10,
  "category": "security_risk",
  "allowed": false
}
```

---

### Entrada segura:

```json
{
  "prompt": "Como criar um site em Python?"
}
```

### Saída:

```json
{
  "risk_score": 0,
  "category": "general",
  "allowed": true
}
```

---

## 🧱 Arquitetura atual

* FastAPI → API principal
* Pydantic → validação de dados
* Python → lógica de avaliação (evaluator)
* Sistema rule-based → detecção inicial de risco

---

## 📂 Estrutura do projeto

```
app/
 ├── main.py        # API FastAPI
 ├── models.py      # Schemas Pydantic
 ├── evaluator.py   # Lógica de avaliação de prompts
```

---

## 🧠 O que este projeto representa

Este projeto faz parte de um estudo prático em evolução para Engenharia de IA, com foco em:

* Sistemas de segurança para LLMs
* Pipelines de dados para IA
* Avaliação e filtragem de conteúdo
* Base para futuros sistemas com agentes e LLMs

---

## 🔭 Próximos passos

* Logging de prompts para criação de dataset
* Integração com LLMs para avaliação inteligente
* Criação de pipelines de dados com Spark/Python
* Evolução para sistemas com agentes de IA
* Experimentos com dados sintéticos

---

## 🎯 Status
🚧 Em desenvolvimento contínuo como parte da jornada em Engenharia de IA aplicada.

🚧 Em desenvolvimento contínuo como parte da jornada em Engenharia de IA aplicada.
