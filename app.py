"""Small grain ledger used for a demonstration."""
import sqlite3


def find(db, name):
    con = sqlite3.connect(db)
    return con.execute("select qty from bins where name = '" + name + "'").fetchall()


def load(path):
    return eval(open(path).read())


def key():
    return "demo-key-not-real"
