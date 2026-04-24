import mysql.connector
import pandas as pd


import warnings
warnings.filterwarnings('ignore', category=UserWarning)

def main():
    try:
        
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='', 
            database='company_db'
        )
        cursor = conn.cursor()

      
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS employees (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                age INT,
                department VARCHAR(50)
            )
        ''')
        conn.commit()
        print("✅ Đã kiểm tra/tạo bảng 'employees' thành công.\n")

      
        print("=== NHẬP LIỆU NHÂN VIÊN ===")
        while True:
            name = input("Nhập tên nhân viên (hoặc gõ 'q' để thoát): ")
            if name.strip().lower() == 'q':
                break
                
            try:
                age = int(input("Nhập tuổi: "))
                department = input("Nhập phòng ban (VD: HR, Dev, Finance): ")
                
                
                cursor.execute(
                    'INSERT INTO employees (name, age, department) VALUES (%s, %s, %s)',
                    (name, age, department)
                )
                conn.commit() 
                print(f"-> Đã lưu nhân viên '{name}' vào database!\n")
            except ValueError:
                print("-> Lỗi: Tuổi phải là số nguyên. Vui lòng thử lại!\n")

      
        print("\n=== DANH SÁCH TOÀN BỘ NHÂN VIÊN ===")
      
        df = pd.read_sql('SELECT * FROM employees', conn)
        
        if df.empty:
            print("Bảng nhân viên hiện đang trống.")
        else:
            print(df.to_string(index=False)) 

     
        if not df.empty:
            print("\n=== THỐNG KÊ THEO PHÒNG BAN ===")
            stats = df.groupby('department').agg(
                so_luong=('name', 'count'),
                tuoi_trung_binh=('age', 'mean'),
                tuoi_cao_nhat=('age', 'max')
            ).reset_index()
            
           
            stats['tuoi_trung_binh'] = stats['tuoi_trung_binh'].round(1) 
            print(stats.to_string(index=False))

    except mysql.connector.Error as err:
        print(f"❌ Lỗi kết nối MySQL: {err}")
    finally:
       
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
        if 'conn' in locals() and conn.is_connected():
            conn.close()
            print("\nĐã đóng kết nối cơ sở dữ liệu.")

if __name__ == "__main__":
    main()