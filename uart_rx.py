import sys
import csv
import serial # Requires: pip install pyserial

def calculate_checksum(data_str):
    """Calculates XOR checksum of a string"""
    checksum = 0
    for char in data_str:
        checksum ^= ord(char)
    return checksum

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 uart_rx.py <port_path>")
        print("Example: python3 uart_rx.py /dev/pts/3")
        return

    port_name = sys.argv[1]
    
    try:
        ser = serial.Serial(port_name, baudrate=115200, timeout=1)
        print(f"Listening on {port_name}...")
        
        # Print a nice header for the terminal output
        print(f"{'TIME(ms)':<10} | {'AX':<6} {'AY':<6} {'AZ':<6} | {'GX':<6} {'GY':<6} {'GZ':<6} | {'ALT':<7} | {'TEMP':<6}")
        print("-" * 80)

        with open('sample_output.csv', 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Timestamp", "Ax", "Ay", "Az", "Gx", "Gy", "Gz", "Alt", "Temp"])
            
            while True:
                if ser.in_waiting > 0:
                    try:
                        line = ser.readline().decode('utf-8').strip()
                    except UnicodeDecodeError:
                        continue 

                    if not line:
                        continue

                    if line.startswith('$') and '*' in line:
                        try:
                            content, received_chk_hex = line[1:].rsplit('*', 1)
                            calculated_chk = calculate_checksum(content)
                            received_chk = int(received_chk_hex, 16)
                            
                            if calculated_chk == received_chk:
                                parts = content.split(',')
                                # parts[0]=L1, parts[1]=Time, parts[2..4]=Accel, parts[5..7]=Gyro, parts[8]=Alt, parts[9]=Temp
                                
                                # 1. Log to CSV
                                writer.writerow(parts[1:]) 
                                
                                # 2. Print ALL fields formatted cleanly to terminal
                                # The :<6 syntax adds padding to align columns
                                print(f"{parts[1]:<10} | {parts[2]:<6} {parts[3]:<6} {parts[4]:<6} | {parts[5]:<6} {parts[6]:<6} {parts[7]:<6} | {parts[8]:<7} | {parts[9]:<6}")
                            else:
                                print(f"[ERROR] Checksum Mismatch")
                                
                        except ValueError:
                            print("[ERROR] Parse Error")
                            
    except KeyboardInterrupt:
        print("\nStopping receiver...")
    except serial.SerialException as e:
        print(f"Could not open port {port_name}: {e}")

if __name__ == "__main__":
    main()