import pymysql as SQL
def DB_Connect():
    db=SQL.connect(host="localhost",port=3306,user="root",passwd="1234",database="pyproject",cursorclass=SQL.cursors.DictCursor)
    smt=db.cursor()
    return db,smt

def getAllData(query):
    db,smt=DB_Connect()
    smt.execute(query)
    records=smt.fetchall()
    return(records)

def saveRecord(query):
    try:
        db,smt=DB_Connect()
        smt.execute(query)
        db.commit()
        db.close()
        return({'status':True,'msg':'Record Submitted'})
    except Exception as e:
        return({'status':False,'msg':e})

def getById(query):
    db,smt=DB_Connect()
    smt.execute(query)
    records=smt.fetchone()
    return(records)

def editRecord(query):
    try:
        db,smt=DB_Connect()
        smt.execute(query)
        db.commit()
        db.close()
        return({'status':True,'msg':'Record Edited Successfully'})
    except Exception as e:
        return({'status':False,'msg':e})

def deleteRecord(query):
    try:
        db,smt=DB_Connect()
        smt.execute(query)
        db.commit()
        db.close()
        return({'status':True,'msg':'Record Deleted Successfully'})
    except Exception as e:
        return({'status':False,'msg':e})
