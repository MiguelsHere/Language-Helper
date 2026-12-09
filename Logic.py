from mysql import connector

class Logic:

    con = None
    cursor = None

    def __init__(self):
        try:
            self.con = connector.connect(user='root', password='', host='localhost', database='language_helper')
            self.cursor = self.con.cursor(prepared=True)
        except Exception as e:
            print(e)

    #collection

    def fetch_all_collections(self):
        try:
            stmt = """SELECT collection_id, collection_name, language, category FROM collection"""

            self.cursor.execute(stmt)
            cont = self.cursor.fetchall()
        except Exception as e:
            print(e)
            return None
        return cont
    
    def create_collection(self, name:str, language:str, category:str) -> bool:
        try:
            stmt = """INSERT INTO collection(collection_name,language,category) 
                    VALUES (%s,%s,%s)"""

            self.cursor.execute(stmt, (name, language, category))
            self.con.commit()
        except Exception as e:
            print(e)
            return False
        return True
    
    def delete_collection(self, collection_id: int) -> bool:
        try:
            stmt = """DELETE FROM collection WHERE collection_id = %s"""
            
            self.cursor.execute(stmt, (collection_id,))
            self.con.commit()
        except Exception as e:
            print(e)
            return False
        return True

    def update_collection(self, collection_id: int, name:str, language:str, category:str):
        try:
            stmt = """UPDATE collection SET collection_name = %s, language = %s, category= %s  
                    WHERE collection_id = %s"""

            self.cursor.execute(stmt, (name,language,category,collection_id))
            self.con.commit()
        except Exception as e:
            print(e)
            return False
        return True

    #word
    
    def fetch_all_words(self, collection_id: int):
        try:
            stmt = """SELECT word_id, word, translation, last_try FROM word WHERE collection_id = %s"""

            self.cursor.execute(stmt, (collection_id,))
            cont = self.cursor.fetchall()
        except Exception as e:
            print(e)
            return None
        return cont
    
    def add_vocab(self, word: str, translation: str, collection_id: int) -> bool:
        try:
            stmt = """INSERT INTO word(word,translation, collection_id) 
                    VALUES (%s,%s,%s)"""

            self.cursor.execute(stmt, (word, translation, collection_id))
            self.con.commit()
        except Exception as e:
            print(e)
            return False
        return True

    def delete_word(self, word_id: int) -> bool:
        try:
            stmt = """DELETE FROM word WHERE word_id = %s"""
            
            self.cursor.execute(stmt, (word_id,))
            self.con.commit()
        except Exception as e:
            print(e)
            return False
        return True

    def update_word(self, word_id: int, word:str, translation:str):
        try:
            stmt = """UPDATE word SET word = %s, translation = %s
                    WHERE word_id = %s"""

            self.cursor.execute(stmt, (word,translation,word_id))
            self.con.commit()
        except Exception as e:
            print(e)
            return False
        return True

    def update_attempt(self, word_id:int, attempt:str):
        try:
            stmt = """UPDATE word SET last_try = %s
                    WHERE word_id = %s"""

            self.cursor.execute(stmt, (attempt,word_id))
            self.con.commit()
        except Exception as e:
            print(e)
            return False
        return True

