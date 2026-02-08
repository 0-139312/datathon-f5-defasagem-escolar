# Datathon F5 — API de Predição de Risco de Defasagem

## Visão Geral

Este projeto implementa um **pipeline completo de Machine Learning** para prever o **risco de defasagem** de estudantes, desde o pré-processamento dos dados até a disponibilização do modelo via **API REST com FastAPI**.

O foco está em **reprodutibilidade**, **testabilidade** e **clareza para avaliação técnica**.

---

## Problema

Dado um conjunto de características educacionais e demográficas (ex.: ano de nascimento, indicadores de engajamento e desempenho), o objetivo é **classificar o risco de defasagem** do aluno.

A métrica priorizada é o **Recall da classe de risco**, pois o custo de não identificar um aluno em risco é maior do que um falso positivo.

---

## Pipeline do Projeto

1. **Pré-processamento**

   * Leitura da base de dados
   * Criação da variável alvo (`risco_defasagem`)
   * Seleção de features numéricas relevantes

2. **Engenharia de Features**

   * Criação de variáveis derivadas para melhorar a capacidade preditiva

3. **Treinamento**

   * Separação treino/teste
   * Normalização com `StandardScaler`
   * Treinamento do modelo
   * Persistência do artefato (`model.joblib`)

4. **API**

   * Endpoint `/predict` para inferência
   * Retorno da classe predita e probabilidades

5. **Testes Automatizados**

   * Testes de pré-processamento
   * Testes de engenharia de features
   * Testes do artefato do modelo
   * Testes da API

---

## Estrutura do Projeto

```
Datathon_F5/
│
├── app/
│   ├── main.py
│   └── model/
│       └── model.joblib
│
├── src/
│   ├── train.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   └── __init__.py
│
├── tests/
│   ├── test_api.py
│   ├── test_model.py
│   ├── test_preprocessing.py
│   └── test_train.py
│
├── data/
│   └── base.xlsx
│
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Como executar o projeto

### Criar ambiente virtual

```bash
python -m venv .venv
```

### Ativar o ambiente

Windows (PowerShell):

```bash
.venv\Scripts\Activate.ps1
```

Linux / Mac:

```bash
source .venv/bin/activate
```

### Instalar dependências

```bash
pip install -r requirements.txt
```

---

## Treinamento do modelo

```bash
python src/train.py
```

Ao final do treinamento, o modelo será salvo em:

```
app/model/model.joblib
```

O script exibe o **Recall da classe de risco** no conjunto de teste.

---

## Executar a API

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em:

```
http://127.0.0.1:8000
```

Documentação interativa (Swagger):

```
http://127.0.0.1:8000/docs
```

---

## Exemplo de requisição `/predict`

```bash
curl -X POST http://127.0.0.1:8000/predict \
-H "Content-Type: application/json" \
-d '{
  "dados": {
    "Ano nasc": 2005,
    "IEG": 6.5,
    "IDA": 5.2,
    "IPV": 7.1
  }
}'
```

### Exemplo de resposta

```json
{
  "classe_predita": -1,
  "probabilidades": {
    "0": 0.155,
    "1": 0.015,
    "2": 0.01,
    "-5": 0,
    "-4": 0,
    "-3": 0.03,
    "-2": 0.07,
    "-1": 0.72
  }
}
```

---

## Executando com Docker

docker build -t datathon-f5 .
docker run -p 8000:8000 datathon-f5

Acesse: http://localhost:8000/docs

## Testes automatizados

Para executar todos os testes:

```bash
pytest -v
```

Cobertura:

* Pré-processamento
* Engenharia de features
* Treinamento
* API

---

## Métrica Principal

* **Recall da classe de risco**

Essa escolha garante maior sensibilidade para identificar alunos em situação crítica.

---

## Status do Projeto

✔ Pipeline completo
✔ API funcional
✔ Testes automatizados passando
✔ Projeto pronto para avaliação técnica

---

## 👤 Autor

Projeto desenvolvido para o **Datathon FIAP Fase 5**.
