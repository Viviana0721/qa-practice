def test_all_null(register_page):
    register_page.register("","","","")
    assert register_page.wait_for_message("请填写完整信息") == "请填写完整信息"

def test_enter_different_passwords(register_page):
    register_page.register("tester","tester@xx.com","123","321")
    assert register_page.wait_for_message("两次密码不一致") == "两次密码不一致"

def test_enter_two_same_passwords(register_page):
    register_page.register("tester","tester@xx.com","123","123")
    assert register_page.wait_for_message("注册成功") == "注册成功"