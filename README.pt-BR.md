Português | [English](README.md)

# ai-night-shift

Faz agentes de IA trabalharem sem ninguém na frente, sem perder o que já fizeram e sem ficar parados.

Nasceu de uma falha real: sessões de agentes rodavam em horário marcado, batiam no limite de tempo ou de custo no meio da tarefa, e a sessão seguinte começava do zero. Duas regras resolveram: cada etapa termina com uma linha de passagem carimbada, e quem supervisiona julga a sessão pela passagem recente, nunca por "o processo está vivo".

## O que faz

- Lê uma fila em Markdown (`## ORDER N`) e lista as ordens abertas, as prioritárias primeiro.
- Marca a ordem como feita (`## DONE N`).
- Carimba no topo do arquivo de status a linha `HANDOFF (data hora): onde parei, próximo passo`.
- `stale` sai com código 1 quando não houve passagem no prazo, para o supervisor agir.

Python 3.9+, só biblioteca padrão. Não usa a internet.

## Instalar e usar

```
git clone https://github.com/lucianatimnordeste-gif/ai-night-shift
cd ai-night-shift
python night_shift.py open exemplos/queue.md
python night_shift.py handoff exemplos/status.md "parei no passo 2, próximo: rodar testes"
python night_shift.py stale exemplos/status.md --max-min 30
python night_shift.py done exemplos/queue.md 1
```

## Usar com o Claude

A skill está pronta em um arquivo: `ai-night-shift-skill.zip`, na raiz deste repositório.

- **Claude no navegador ou app de computador:** Customize > Skills > + Add e envie o ZIP. "Code execution and file creation" precisa estar ligado em Settings > Capabilities.
- **Claude Code:** descompacte e ponha a pasta `ai-night-shift` dentro de `~/.claude/skills/`.

Depois diga ao agente: "trabalhe a fila com ai-night-shift". Esta configuração é só uma vez.

## Testar

```
pip install pytest
python -m pytest tests
```

Licença MIT.
