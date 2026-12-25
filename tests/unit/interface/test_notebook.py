"""O notebook do Colab só oferece modelos que têm perfil distribuído."""

import ast
import json
import re
from pathlib import Path

from po_multiagente.config import ConfiguracaoExecucao, carregar_perfil

NOTEBOOK = Path("notebooks/colab.ipynb")


def _campo_modelo() -> tuple[str, list[str]]:
    celulas = json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]
    codigo = "".join("".join(c["source"]) for c in celulas if c["cell_type"] == "code")
    achado = re.search(r'^modelo = "([^"]+)"\s*# @param (\[.*\])$', codigo, re.MULTILINE)
    assert achado, "campo modelo não encontrado no notebook"
    return achado[1], ast.literal_eval(achado[2])


def test_opcoes_do_notebook_tem_perfil() -> None:
    padrao, opcoes = _campo_modelo()
    assert padrao == ConfiguracaoExecucao().perfil_modelo
    assert "gemini-3.5-flash" in opcoes
    for nome in opcoes:
        assert carregar_perfil(nome).id == nome
