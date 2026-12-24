from flask import render_template, redirect , flash , url_for, request
from app.form import CadastrarForm, LoginForm, EditarPerfilForm, FormPost
from app.models import Usuario, Post
from app import app, db, bcrypt
from flask_login import login_user, logout_user, current_user, login_required
import secrets
import os
from PIL import Image

@app.route('/', methods=['GET', 'POST'])
def home():
    posts = Post.query.all()
    return render_template('home.html', posts=posts)
    
@app.route('/contato')
def contato():
    return render_template('contato.html')
    
@app.route('/usuarios')
@login_required
def usuarios():
    usuarios = Usuario.query.all()
    return render_template('usuarios.html', usuarios=usuarios)

@app.route('/login', methods=['GET', 'POST'])
def login():
    loginform = LoginForm()
    cadastrarform = CadastrarForm()

    if loginform.validate_on_submit() and 'botao_submit_login' in request.form:
        usuario = Usuario.query.filter_by(email=loginform.email.data).first()
        if usuario and bcrypt.check_password_hash(usuario.senha,loginform.senha.data):
            login_user(usuario, remember=loginform.lembrar_dados.data)
            flash(f'Login feito com sucesso no E-mail {loginform.email.data}', 'alert-success')
            par_next = request.form.get('next') or request.args.get('next')
            if par_next:
                return redirect(par_next)
            else:
                return redirect(url_for('home'))
        else:
            flash(f'E-mail ou senha incorreta.', 'alert-danger')

    if cadastrarform.validate_on_submit() and 'botao_submit_cadastrar' in request.form:
        senha_crypto = bcrypt.generate_password_hash(loginform.senha.data)
        usuario = Usuario(
            nome=cadastrarform.nome.data,
            email=cadastrarform.email.data,
            senha=senha_crypto,
            )
        db.session.add(usuario)
        db.session.commit()
        flash(f'Conta cadastrada com sucesso no E-mail {cadastrarform.email.data}', 'alert-success')

    return render_template('login.html', loginform=loginform, cadastrarform=cadastrarform)


@app.route('/sair')
def sair():
    logout_user()
    flash('Saiu do seu perfil com sucesso', 'alert-success')
    return redirect(url_for('home'))

@app.route('/perfil')
@login_required
def perfil():
    foto_perfil = url_for('static',filename='foto_perfil/{}'.format(current_user.foto_perfil))
    return render_template('perfil.html', foto_perfil=foto_perfil)


@app.route('/post/criar', methods=['GET', 'POST'])
@login_required
def criar_post():

    form_post = FormPost()
    if form_post.validate_on_submit() and 'btn_submit_post' in request.form:
        post = Post(titulo=form_post.titulo.data, corpo=form_post.corpo.data, autor=current_user)
        db.session.add(post)
        db.session.commit()
        flash('Post criado com sucesso', 'alert-success')
        return redirect(url_for('home'))
    if form_post.validate_on_submit() and 'btn_submit_editar' in request.form:
        pass
    if form_post.validate_on_submit() and 'btn_submit_excluir' in request.form:
        pass
    

    return render_template('criarpost.html', form_post=form_post)



def salvar_imagem(imagem):
    codigo = secrets.token_hex(8)
    nome, extensao = os.path.splitext(imagem.filename)
    nome_arquivo = nome + codigo + extensao
    caminho_completo = os.path.join(app.root_path, 'static/foto_perfil', nome_arquivo)
    tamanho = (200, 200)
    imagem_reduzida = Image.open(imagem)
    imagem_reduzida.thumbnail(tamanho)
    imagem_reduzida.save(caminho_completo)
    return nome_arquivo


def atualizar_cursos(form):
    lista_cursos =[]
    for campo in form:
        if 'curso_' in campo.name:
            if campo.data:
                lista_cursos.append(campo.label.text)
    return ';'.join(lista_cursos)





@app.route('/perfil/editar', methods=['GET', 'POST'])
@login_required
def editar_perfil():
    editar_perfil_form = EditarPerfilForm()

    if editar_perfil_form.validate_on_submit():
        current_user.nome = editar_perfil_form.nome.data
        current_user.email = editar_perfil_form.email.data
        if editar_perfil_form.foto_perfil.data:
            nome_imagem = salvar_imagem(editar_perfil_form.foto_perfil.data)
            current_user.foto_perfil = nome_imagem
        current_user.cursos = atualizar_cursos(editar_perfil_form)
        db.session.commit()
        flash('Perfil atualizado com sucesso.', 'alert-success')
        return redirect(url_for('perfil'))
    elif request.method == 'GET':
        editar_perfil_form.nome.data = current_user.nome
        editar_perfil_form.email.data = current_user.email
        

    foto_perfil = url_for('static',filename='foto_perfil/{}'.format(current_user.foto_perfil))

    return render_template('editarperfil.html', foto_perfil=foto_perfil, editar_perfil_form=editar_perfil_form)