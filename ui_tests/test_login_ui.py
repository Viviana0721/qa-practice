def test_wrong_password(login_page):
    login_page.login("tester", "wrong")
    assert login_page.wait_for_message("用户名或密码错误") == "用户名或密码错误"


def test_correct_password(login_page):
    login_page.login("tester", "123456")
    assert login_page.wait_for_message("登录成功") == "登录成功"


def test_empty_input(login_page):
    login_page.login("", "")
    assert login_page.wait_for_message("请输入用户名和密码") == "请输入用户名和密码"


def test_only_username(login_page):
    login_page.login("tester", "")
    assert login_page.wait_for_message("请输入用户名和密码") == "请输入用户名和密码"


def test_only_password(login_page):
    login_page.login("","123456")
    assert login_page.wait_for_message("请输入用户名和密码") == "请输入用户名和密码"