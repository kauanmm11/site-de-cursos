from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.fields import BooleanField
from app.models import Usuario
from flask_login import current_user


class CadastrarForm(FlaskForm):
    nome = StringField('Nome do Usuário', validators=[DataRequired()])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired(), Length(6, 20)])
    confirmacao = PasswordField('Confirmação da Senha', validators=[DataRequired(), EqualTo('senha')])
    botao_submit_cadastrar = SubmitField('Cadastrar')

    def validate_email(self, email):
        usuario = Usuario.query.filter_by(email=email.data).first()
        if usuario:
            raise ValidationError('E-mail já cadastrado. Cadastre-se com outro e-mail ou faça login para continuar')


class LoginForm(FlaskForm):
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired(), Length(6,20)])
    lembrar_dados = BooleanField('Lembrar Dados de Acesso')
    botao_submit_login = SubmitField('Login')


class EditarPerfilForm(FlaskForm):
    nome = StringField('Nome de Usuário', validators=[DataRequired()])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    foto_perfil = FileField('Atualizar foto de perfil', validators=[FileAllowed(['jpg','png'])])

    curso_python = BooleanField('Python Impressionador')
    curso_excel = BooleanField('Excel Impressionador')
    curso_powerbi = BooleanField('Power BI Impressionador')
    curso_vba = BooleanField('VBA Impressionador')
    curso_vba = BooleanField('Apressentação Impressionadoras')
    curso_sql = BooleanField('SQL Impressionadoras')

    botao_submit_editarperfil = SubmitField('Confirmar Edição')

    def validate_email(self, email):
        if current_user.email != email.data:
            usuario = Usuario.query.filter_by(email=email.data).first()
            if usuario:
                raise ValidationError('Já existe um usuario com esse e-mail.')

class FormPost(FlaskForm):
    titulo = StringField('Titulo do Post', validators=[DataRequired()])
    corpo = TextAreaField('Conteudo do Post', validators=[DataRequired()])
    btn_submit_post = SubmitField('Criar Post')
    btn_submit_editar = SubmitField('Editar')
    btn_submit_excluir = SubmitField('Excluir')
