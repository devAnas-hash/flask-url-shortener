from datetime import datetime
from flask import Blueprint, render_template, request, redirect, flash, url_for
from models import db, URL
from utils.generator import generate_short_code
from utils.validator import is_valid_url
from utils.qrcode_gen import generate_qr_base64

# Error Fix: 'name' is not defined, it should be '__name__'
bp = Blueprint('main', __name__)

@bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        original_url = request.form.get('original_url', '').strip()
        custom_alias = request.form.get('custom_alias', '').strip() or None

        if not is_valid_url(original_url):
            flash('Invalid URL scheme. Please include http:// or https://', 'error')
            return render_template('index.html')

        # Duplicate Original URL Detection
        if not custom_alias:
            existing = URL.query.filter_by(original_url=original_url, custom_alias=None).first()
            if existing:
                flash('URL already shortened!', 'success')
                full_url = request.host_url + existing.short_code
                qr_code = generate_qr_base64(full_url)
                return render_template('index.html', short_url=full_url, qr_code=qr_code)

        # Handle Custom Alias or Generate Short Code
        code = custom_alias if custom_alias else generate_short_code()

        # Check if code collision exists
        collision = URL.query.filter(
            (URL.short_code == code) | (URL.custom_alias == code)
        ).first()

        if collision:
            if custom_alias:
                flash('Custom alias already taken. Choose another one.', 'error')
                return render_template('index.html')
            
            # Loop safely if auto-generated code collides
            while collision:
                code = generate_short_code()
                collision = URL.query.filter_by(short_code=code).first()

        # Logic Fix: Simplified short_code assignment
        new_url = URL(
            original_url=original_url, 
            short_code=code, 
            custom_alias=custom_alias
        )
        
        try:
            db.session.add(new_url)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            flash('An error occurred while saving the URL.', 'error')
            return render_template('index.html')

        final_code = custom_alias or new_url.short_code
        full_short_url = request.host_url + final_code
        qr_code = generate_qr_base64(full_short_url)

        flash('URL successfully shortened!', 'success')
        return render_template('index.html', short_url=full_short_url, qr_code=qr_code)

    return render_template('index.html')

@bp.route('/history')
def history():
    search = request.args.get('search', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = 10

    query = URL.query
    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            (URL.original_url.like(search_filter)) | 
            (URL.short_code.like(search_filter)) | 
            (URL.custom_alias.like(search_filter))
        )

    pagination = query.order_by(URL.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return render_template('history.html', pagination=pagination, search=search)

# Error Fix: Route syntax was '/edit/[int:id](int:id)', changed to standard Flask '<int:id>'
@bp.route('/edit/<int:id>', methods=['POST'])
def edit_url(id):
    url_obj = URL.query.get_or_404(id)
    new_alias = request.form.get('custom_alias', '').strip() or None

    if new_alias:
        collision = URL.query.filter(
            ((URL.short_code == new_alias) | (URL.custom_alias == new_alias)) & 
            (URL.id != id)
        ).first()

        if collision:
            flash('Alias already in use.', 'error')
            return redirect(url_for('main.history'))

    url_obj.custom_alias = new_alias
    
    try:
        db.session.commit()
        flash('URL updated successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Failed to update URL.', 'error')

    return redirect(url_for('main.history'))

# Error Fix: Route syntax fixed here as well
@bp.route('/delete/<int:id>', methods=['POST'])
def delete_url(id):
    url_obj = URL.query.get_or_404(id)
    
    try:
        db.session.delete(url_obj)
        db.session.commit()
        flash('URL deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Failed to delete URL.', 'error')

    return redirect(url_for('main.history'))

# Improvement: Changed '<code__>' to '<string:code>' for better readability
@bp.route('/<string:code>')
def fallback_redirect(code):
    url_record = URL.query.filter(
        (URL.short_code == code) | (URL.custom_alias == code)
    ).first_or_404()

    url_record.clicks += 1
    url_record.last_visited = datetime.utcnow()
    
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()

    return redirect(url_record.original_url)