from project import interest
from project import execute_choice_2
from project import execute_choice_3
from project import Account
import pytest
import datetime

today = datetime.date.today()
yesterday = (today - datetime.timedelta(days=1))
INTEREST = {
    "Bronze": 1.001,
    "Silver": 1.005,
    "Gold": 1.01,
    "Diamond": 1.02,
    "Platinum": 1.05
    }


def test_interest():
    #test same day
    assert interest(balance=10, level="Bronze", date=today, interest=INTEREST)== False
    assert interest(balance=100, level="Silver", date=today, interest=INTEREST)== False
    assert interest(balance=1000, level="Gold", date=today, interest=INTEREST)== False
    assert interest(balance=10000, level="Diamond", date=today, interest=INTEREST)== False
    assert interest(balance=1000000000, level="Platinum", date=today, interest=INTEREST)== False
    #test one day ago
    assert interest(balance=10, level="Bronze", date=yesterday, interest=INTEREST) == pytest.approx((0.01, 10.01))
    assert interest(balance=100, level="Silver", date=yesterday, interest=INTEREST) == pytest.approx((0.5, 100.5))
    assert interest(balance=1000, level="Gold", date=yesterday, interest=INTEREST) == pytest.approx((10.0, 1010.0))
    assert interest(balance=10000, level="Diamond", date=yesterday, interest=INTEREST) == pytest.approx((200.0, 10200.0))
    assert interest(balance=1000000000, level="Platinum", date=yesterday, interest=INTEREST) == pytest.approx((50000000.0, 1050000000.0))


def test_execute_choice_2(monkeypatch):
    account = Account(100)
    monkeypatch.setattr("builtins.input", lambda _: "25")
    execute_choice_2(account)
    assert account.balance == 25.0


def test_execute_choice_3_valid_withdrawal(monkeypatch):
    account = Account(capacity=100)
    account.balance = 50
    monkeypatch.setattr("builtins.input", lambda _: "20")
    execute_choice_3(account)
    assert account.balance == 30.0