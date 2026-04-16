from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, Length, NumberRange

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Mật khẩu", validators=[DataRequired(), Length(min=6)])
    submit = SubmitField("Đăng nhập")

class RegisterForm(FlaskForm):
    name = StringField("Họ tên", validators=[DataRequired(), Length(min=2, max=120)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Mật khẩu", validators=[DataRequired(), Length(min=6)])
    submit = SubmitField("Đăng ký")

class BookForm(FlaskForm):
    title = StringField("Tên sách", validators=[DataRequired()])
    author = StringField("Tác giả", validators=[DataRequired()])
    genre = StringField("Thể loại")
    isbn = StringField("ISBN")
    total_copies = IntegerField("Tổng số bản", validators=[DataRequired(), NumberRange(min=1)])
    submit = SubmitField("Lưu")
