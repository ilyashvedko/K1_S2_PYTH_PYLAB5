def f1(str1):
    if str1 is None:
        return None
    gl = "aeiouаеёиоуыэюя"
    pos_gl = None
    pos_sgl = None
    for num, s in enumerate(str1):
        if s.isalpha() and s.lower() in gl:
            pos_gl = num
        elif s.isalpha() and s.lower() not in gl:
            pos_sgl = num
    if pos_gl is None or pos_sgl is None:
        return None
    if pos_gl <= pos_sgl:
        return str1[pos_gl+1:pos_sgl]
    else:
        return str1[pos_sgl+1:pos_gl]

def f2(d):
    return {key:f1(value) for key, value in d.items()
           if value is not None and f1(value) is not None}



