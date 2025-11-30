from flask import Blueprint, request, jsonify
from .validators import validate_cpf

bp = Blueprint('main', __name__)


@bp.route('/validate-cpf', methods=['GET'])
def validate_cpf_endpoint():
    """Endpoint GET /validate-cpf?cpf=<cpf>

    Retorna JSON com campos: `cpf`, `valid` (bool) e `reason` (mensagem).
    """
    cpf = request.args.get('cpf', '')
    valid, reason = validate_cpf(cpf)
    return jsonify({'cpf': cpf, 'valid': valid, 'reason': reason}), 200
