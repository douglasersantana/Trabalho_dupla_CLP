from tkinter import *
import ast
from typing import List, Dict, Any

class TraceTable:
    def __init__(self, code: str):
        self.code = code
        self.trace: List[Dict[str, Any]] = []
        self.vars: Dict[str, Any] = {}
        self.lines = code.splitlines()

    def _record_state(self, lineno: int, statement: str):
        snapshot = {k: v for k, v in self.vars.items() if not k.startswith("__")}
        self.trace.append({'Line': lineno, 'Code': statement.strip(), 'Vars': snapshot})

    def run(self):
        tree = ast.parse(self.code)
        for node in tree.body:
            lineno = node.lineno
            statement = self.lines[lineno - 1]
            code_obj = compile(ast.Module([node], []), filename="<ast>", mode="exec")
            exec(code_obj, self.vars)  # Corrigi pra manter escopo
            self._record_state(lineno, statement)
        return self.trace

def format_trace_table(trace: List[Dict[str, Any]]) -> str:
    if not trace:
        return "Nenhuma saída."

    var_names = sorted({var for entry in trace for var in entry['Vars'].keys()})
    header = ['Linha', 'Código'] + var_names
    rows = []

    rows.append("{:<6} {:<30} {}".format(header[0], header[1], "  ".join(f"{v:<10}" for v in var_names)))
    rows.append("-" * 80)

    for entry in trace:
        linha = entry['Line']
        codigo = entry['Code']
        valores = "  ".join(f"{entry['Vars'].get(var, ''):<10}" for var in var_names)
        rows.append("{:<6} {:<30} {}".format(linha, codigo, valores))

    return "\n".join(rows)

def executa_trace():
    codigo = caixa.get('1.0', END).strip()
    if not codigo:
        caixa.delete('1.0', END)
        caixa.insert(END, "Digite um código Python para executar o teste de mesa.")
        return
    try:
        tracer = TraceTable(codigo)
        resultado = tracer.run()
        saida = format_trace_table(resultado)
    except Exception as e:
        saida = f'Erro ao processar o código:\n{str(e)}'
    caixa.delete('1.0', END)
    caixa.insert(END, saida)

form = Tk()
form.title('Teste de Mesa com AST')
form.geometry('1000x600')

Label(form, text='Digite o código Python:').grid(column=0, row=0, padx=10, pady=5, sticky=W)
Label(form, text='Resultado do Teste de Mesa:').grid(column=1, row=0, padx=10, pady=5, sticky=W)

caixa = Text(form, width=100, height=30)
caixa.grid(column=0, row=1, columnspan=2, padx=10, pady=5)

botaoexecuta = Button(form, text='Executar Teste de Mesa', command=executa_trace)
botaoexecuta.grid(column=0, row=2, padx=10, pady=10, sticky=W)

form.mainloop()
