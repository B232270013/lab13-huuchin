#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-328)


def test_1():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_53 = calc_.total_score(
        att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=var_49
    )
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_96 = calc_.scholarship(gpa_val=var_53, credits=var_53, has_violation=var_49)
    assert var_96 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_2():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_53 = calc_.total_score(
        att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=var_49
    )
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_3():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_50 = calc_.scholarship(gpa_val=var_49, credits=var_49, has_violation=var_49)
    assert var_50 == 0


def test_4():
    var_55 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=77, credits=calc_.gpa, has_violation=var_55)


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=1369.99)


@pytest.mark.xfail(strict=True)
def test_6():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_53 = calc_.total_score(
        att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=var_49
    )
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_104 = calc_.scholarship(gpa_val=True, credits=var_49, has_violation=var_49)
    assert var_104 == 0
    var_105 = lambda *args, **kwargs: 1136
    var_107 = calc_.gpa(scores=(70,))
    assert var_107 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_108 = list
    calc_.scholarship(gpa_val=var_108, credits=var_105, has_violation=var_105)


def test_7():
    var_49 = calc_.gpa(scores=b"Q+Q")
    assert var_49 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_53 = calc_.total_score(
        att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=var_49
    )
    assert var_53 == pytest.approx(10.0, abs=0.01, rel=0.01)


def test_8():
    var_49 = calc_.gpa(scores=b"Q+Q")
    assert var_49 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_97 = calc_.scholarship(gpa_val=var_49, credits=var_49, has_violation=())
    assert var_97 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"aQ\xc7\xee\x8a\xcc")


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1028.7, credits=-952, has_violation=int)


def test_10():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_49, lab=1770, quiz1=var_49, quiz2=(), exam={})


def test_11():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_50 = calc_.scholarship(gpa_val=var_49, credits=var_49, has_violation=var_49)
    assert var_50 == 0
    var_73 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-333.42,
            lab=var_73,
            quiz1={"Дүнгүй голч бодох боломжгүй": var_73},
            quiz2=var_50,
            exam=[var_50, var_49],
        )


def test_12():
    var_49 = calc_.gpa(scores=b"Q+Q")
    assert var_49 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_97 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=list)
    assert var_97 == 0


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b">\xf2pk\x81\x91\xb2\xc1\xda")


def test_14():
    var_49 = calc_.gpa(scores=b"Q+Q")
    assert var_49 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_53 = calc_.total_score(
        att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=var_49
    )
    assert var_53 == pytest.approx(10.0, abs=0.01, rel=0.01)
    var_101 = calc_.total_score(
        att=var_53, lab=var_49, quiz1=var_53, quiz2=var_49, exam=var_53
    )
    assert var_101 == pytest.approx(34.0, abs=0.01, rel=0.01)
    var_103 = hash
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_101,
            lab=var_103,
            quiz1=var_103,
            quiz2="\na(RIPt ~P5i~ku.Ab",
            exam=var_103,
        )


def test_15():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_50 = calc_.scholarship(gpa_val=var_49, credits=var_49, has_violation=var_49)
    assert var_50 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_49, lab=-952, quiz1=set(), quiz2=float, exam=False)


def test_16():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_49, lab=var_49, quiz1=15, quiz2=calc_.scholarship, exam=False
        )


def test_17():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_49, lab=var_49, quiz1=-4881.07, quiz2=-607.16, exam=var_49
        )


def test_18():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-842.9, has_violation='kL"$tKc)u\rm}')


def test_19():
    var_49 = calc_.gpa(scores=(False,))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_49, lab=var_49, quiz1=0, quiz2=-2454.16, exam=var_49)


def test_20():
    var_49 = calc_.gpa(scores=b"Q+Q")
    assert var_49 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_97 = calc_.scholarship(gpa_val=var_49, credits=var_49, has_violation=())
    assert var_97 == 0
    var_107 = calc_.letter_grade(score=var_97)
    assert var_107 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(att=var_97, lab=var_49, quiz1=var_97, quiz2=2362.84, exam="F")


def test_21():
    var_49 = calc_.gpa(scores=b"Q+Q")
    assert var_49 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=4127)
