import re


def _only_digits(s: str) -> str:
    return re.sub(r"\D", "", s or "")


def validate_cpf(cpf_str: str):
    """Valida um CPF brasileiro simples.

    Retorna tupla `(valid: bool, reason: str)`.
    """
    cpf = _only_digits(cpf_str)
    if len(cpf) != 11:
        return False, 'CPF deve conter 11 dígitos'

    # CPFs com todos os dígitos iguais são inválidos (ex: 11111111111)
    if cpf == cpf[0] * 11:
        return False, 'CPF inválido (dígitos repetidos)'

    def _calc_digit(slice_digits: str) -> int:
        weight = len(slice_digits) + 1
        total = 0
        for ch in slice_digits:
            total += int(ch) * weight
            weight -= 1
        r = total % 11
        return 0 if r < 2 else 11 - r

    first = _calc_digit(cpf[:9])
    if first != int(cpf[9]):
        return False, 'Dígito verificador 1 incorreto'

    second = _calc_digit(cpf[:10])
    if second != int(cpf[10]):
        return False, 'Dígito verificador 2 incorreto'

    return True, 'CPF válido'
