import pytest

@pytest.mark.parametrize(
    "username,password,expected",
    [
        ("tester", "wrong","用户名或密码错误"),
        ("tester","123456","登录成功"),
        ("","","请输入用户名和密码"),
        ("tester","","请输入用户名和密码"),
        ("","123456","请输入用户名和密码")
    ],
)
def test_login(login_page,username,password,expected):
    login_page.login(username,password)
    assert login_page.wait_for_message(expected) == expected