"""Correção de respostas sintéticas, sem dados pessoais ou OCR."""
def corrigir(gabarito, respostas):
    g = gabarito.upper().split()
    r = respostas.upper().split()
    if not g or len(g) != len(r):
        raise ValueError('Informe a mesma quantidade não vazia de respostas e gabarito.')
    if any(x not in ('A','B','C','D','E') for x in g+r):
        raise ValueError('Use apenas A, B, C, D ou E.')
    erros = [i+1 for i,(a,b) in enumerate(zip(g,r)) if a != b]
    acertos = len(g)-len(erros)
    return {'total':len(g),'acertos':acertos,'erros':erros,'percentual':round(100*acertos/len(g),2)}

if __name__ == '__main__':
    try:
        print(corrigir(input('Gabarito (ex. A B C): '),input('Respostas: ')))
    except ValueError as exc:
        print(f'Entrada inválida: {exc}')
