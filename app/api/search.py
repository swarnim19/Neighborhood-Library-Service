from flask import Blueprint, request, jsonify
from ..extensions import es_client
bp = Blueprint('search', __name__)


@bp.route('', methods=['GET'])
def search():
    q = request.args.get('q')
    if not q:
        return jsonify({'results': []})
    if not es_client.client:
        return jsonify({'error': 'search_unavailable'}), 503
    res = es_client.client.search(index='books', q=q)
    hits = [int(h['_id']) for h in res['hits']['hits']]
    return jsonify({'results': hits})
