import os
import sqlite3
import sys
import random

# ANSI Colors for clean terminal styling
GREEN = "\033[92m"
WHITE = "\033[97m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"

# Global volatile memory for Menu 1 & 2
session_income = 0.0

# Hardcoded Offline Database for Dynamic Next Move Motivations
QUOTES_SKILL = [
    "Sharpen your edge daily; in a changing economy, your competence is your only real leverage.",
    "Master the machine before it seeks to master you. Elevate your technical limits continuously.",
    "True wealth follows specialized knowledge. Never let your core professional skill plateau.",
    "The market pays premium rates for rare technical instincts. Keep upgrading your craft.",
    "An unsharpened blade rusts quickly. Keep practicing, keep learning, dominate your domain.",
    "In the age of automation, be the elite architect whose expertise cannot be coded away.",
    "Compounding isn't just for money. Compound your skills by getting 1% better every single day.",
    "Invest heavily in your cognitive infrastructure. Your mind is the ultimate wealth engine.",
    "When the economy shifts, multi-disciplinary experts survive. Broaden your mastery.",
    "Never rely on yesterday's knowledge to solve tomorrow's high-stakes industrial breakdowns."
]

QUOTES_HEALING = [
    "Grind relentlessly, but remember to disconnect and recharge your soul through raw adventures.",
    "The mountain doesn't care about the stock market. Go out, touch nature, and find your calm.",
    "Rest is not a sign of weakness; it is the strategic maintenance required for peak performance.",
    "Step away from the screens. Let the wilderness reset your focus and heal your mental fatigue.",
    "A broken engine cannot generate power. Protect your peace and take a tactical breather.",
    "Balance the hustle with horizons. Explore the physical world to conquer your internal chaos.",
    "True wealth is having the time to breathe crisp air and stand on summits without a care.",
    "Unplug the system before it burns out. Adventure is the best diagnostic tool for the mind.",
    "Work with absolute intensity, then rest with absolute silence. Respect your natural cycle.",
    "Do not let the system consume your life. Recharge your spirit out in the untamed wild."
]

QUOTES_REWARD = [
    "Provide fiercely for your partner and family, but never neglect your own inner happiness.",
    "Celebrate the wins. Honor your progress by treating yourself and those who hold you down.",
    "Secure your perimeter, bless your inner circle, but save a portion of joy strictly for yourself.",
    "Financial freedom is worthless if you forget how to smile. Enjoy the fruits of your labor.",
    "You bleed for this capital. Spend it wisely to create unforgettable memories with loved ones.",
    "Be a provider to your loved ones, but remain the ultimate custodian of your own fulfillment.",
    "A true master knows how to distribute wealth to others while keeping his own cup overflowing.",
    "Buy the freedom, buy the comfort, and never apologize for enjoying what you earned.",
    "Keep your family protected, your partner happy, and your own self-respect well-rewarded.",
    "Success without self-fulfillment is the ultimate failure. Give yourself the credit you deserve."
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def format_rp(amount):
    return f"Rp {amount:,.0f}".replace(",", ".")

def init_db():
    conn = sqlite3.connect('finance_azkury.db')
    cursor = conn.cursor()
    # Cash flow table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cash_flow (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    ''')
    # Debt tracking tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS debt_ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            creditor TEXT NOT NULL,
            amount REAL NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS repayment_ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            creditor TEXT NOT NULL,
            amount REAL NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # Receivable tracking tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS receivable_ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            debtor TEXT NOT NULL,
            amount REAL NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS invoice_clearance_ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            debtor TEXT NOT NULL,
            amount REAL NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def main_menu():
    while True:
        clear_screen()
        print(f"{GREEN}{BOLD}========================================={RESET}")
        print(f"{WHITE}{BOLD}             FINANCE AZKURY              {RESET}")
        print(f"{GREEN}{BOLD}========================================={RESET}")
        print(f"{GREEN}1.{WHITE} Blue Print Finance")
        print(f"{GREEN}2.{WHITE} Conclusion")
        print(f"{GREEN}3.{WHITE} Saving (Cash Flow Recording)")
        print(f"{GREEN}4.{WHITE} Permanent Cash Flow Blueprint")
        print(f"{GREEN}5.{WHITE} Debt & Receivable Management")
        print(f"{GREEN}6.{WHITE} Check Debt Blueprint")
        print(f"{GREEN}0.{WHITE} Exit")
        print(f"{GREEN}========================================={RESET}")
        
        choice = input(f"{GREEN}Select a number:{RESET} ").strip()
        
        if choice == '1':
            menu_blueprint()
        elif choice == '2':
            menu_conclusion()
        elif choice == '3':
            menu_saving()
        elif choice == '4':
            menu_cash_flow()
        elif choice == '5':
            menu_debt()
        elif choice == '6':
            menu_check_debt()
        elif choice == '0':
            print(f"\n{GREEN}System deactivated. Stay sharp, Tuan Muda.{RESET}")
            sys.exit()
        else:
            input(f"\n{YELLOW}Invalid option. Press Enter to retry...{RESET}")

def wrap_text(text, max_len=36):
    words = text.split()
    lines = []
    current_line = []
    current_len = 0
    for word in words:
        if current_len + len(word) + len(current_line) <= max_len:
            current_line.append(word)
            current_len += len(word)
        else:
            lines.append(" ".join(current_line))
            current_line = [word]
            current_len = len(word)
    if current_line:
        lines.append(" ".join(current_line))
    return lines

def menu_blueprint():
    global session_income
    clear_screen()
    print(f"{GREEN}{BOLD}[ MENU 1: BLUE PRINT FINANCE ]{RESET}\n")
    
    try:
        income_input = input(f"{WHITE}Input your money (Income): Rp {RESET}").strip()
        income_input = income_input.replace(".", "").replace(",", "")
        session_income = float(income_input)
    except ValueError:
        print(f"\n{YELLOW}Invalid numeric input. Returning to main menu.{RESET}")
        input()
        return

    defense_line = session_income * 0.50
    living_expenses = session_income * 0.40
    emergency_fund = session_income * 0.10
    
    attack_line = session_income * 0.50
    blue_chip = attack_line * 0.50
    mutual_funds = attack_line * 0.30
    gov_bonds = attack_line * 0.20

    inc_str = format_rp(session_income)
    def_str = format_rp(defense_line)
    liv_str = format_rp(living_expenses)
    eme_str = format_rp(emergency_fund)
    att_str = format_rp(attack_line)
    blu_str = format_rp(blue_chip)
    mut_str = format_rp(mutual_funds)
    gov_str = format_rp(gov_bonds)

    q_skill = "• Skill Up: " + random.choice(QUOTES_SKILL)
    q_heal = "• Healing: " + random.choice(QUOTES_HEALING)
    q_reward = "• Reward: " + random.choice(QUOTES_REWARD)

    lines_skill = wrap_text(q_skill, 38)
    lines_heal = wrap_text(q_heal, 38)
    lines_reward = wrap_text(q_reward, 38)

    right_column_content = lines_skill + [""] + lines_heal + [""] + lines_reward
    
    left_column_content = [
        f"• Blue Chip Stocks (50%):",
        f"  {blu_str}",
        f"",
        f"• Equity Mutual Funds (30%):",
        f"  {mut_str}",
        f"",
        f"• Government Bonds (20%):",
        f"  {gov_str}"
    ]

    max_rows = max(len(left_column_content), len(right_column_content))
    
    clear_screen()
    print(f"{GREEN}{BOLD}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f" {GREEN}[ COMBINED SYSTEM INCOME: {WHITE}{inc_str}{GREEN} ]{RESET}")
    print(f"{GREEN}                │{RESET}")
    print(f"{GREEN}                ├──► [ 1. DEFENSE LINE (50%): {CYAN}{def_str}{GREEN} ]{RESET}")
    print(f"{GREEN}                │     ├── Biability & Living (40%): {WHITE}{liv_str}{RESET}")
    print(f"{GREEN}                │     └── Emergency Buffer (10%):  {WHITE}{eme_str}{RESET}")
    print(f"{GREEN}                │          {YELLOW}(Halts immediately if the macro-economy collapses){RESET}")
    print(f"{GREEN}                │{RESET}")
    print(f"{GREEN}                └──► [ 2. ATTACK LINE (50%): {CYAN}{att_str}{GREEN} ] ──► WEALTH GENERATOR{RESET}")
    print(f"{GREEN}                                        │{RESET}")
    print(f"{GREEN}                 ┌──────────────────────┴──────────────────────┐{RESET}")
    print(f"{GREEN}                 ▼                                             ▼{RESET}")
    print(f"        {GREEN}[ ASSET ALLOCATION ]                             [ NEXT MOVE ]{RESET}")
    
    for i in range(max_rows):
        left_line = left_column_content[i] if i < len(left_column_content) else ""
        right_line = right_column_content[i] if i < len(right_column_content) else ""
        
        left_padded = f"{left_line:<30}"
        right_padded = f"{right_line:<42}"
        
        if "•" in right_padded:
            parts = right_padded.split(":", 1)
            right_padded = f"{CYAN}{BOLD}{parts[0]}:{RESET}{WHITE}{parts[1]}"
            
        print(f"   {WHITE}{left_padded}{RESET}       {WHITE}{right_padded}{RESET}")

    print(f"{GREEN}                 │                                             │{RESET}")
    print(f"{GREEN}                 └──────────────────────┬──────────────────────┘{RESET}")
    print(f"{GREEN}                                        ▼{RESET}")
    print(f"                        {GREEN}[ SNOWBALL EFFECT: COMPOUND INTEREST ]{RESET}")
    print(f"{GREEN}                                        │{RESET}")
    print(f"{GREEN}                                        ▼{RESET}")
    print(f"                      {GREEN}{BOLD}[ FINANCIAL FREEDOM & EARLY RETIREMENT ]{RESET}")
    print(f"{GREEN}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    
    input(f"\n{WHITE}Blueprint mapped successfully. Press Enter to return to Menu...{RESET}")

def menu_conclusion():
    global session_income
    clear_screen()
    print(f"{GREEN}{BOLD}[ MENU 2: EXECUTIVE FINANCIAL CONCLUSION ]{RESET}\n")
    
    if session_income == 0:
        print(f"{YELLOW}No data found in volatile database. Please run Menu 1 first.{RESET}")
        input(f"\n{WHITE}Press Enter to return...{RESET}")
        return

    def_line = session_income * 0.50
    liv_exp = session_income * 0.40
    eme_fund = session_income * 0.10
    att_line = session_income * 0.50
    stocks = att_line * 0.50
    funds = att_line * 0.30
    bonds = att_line * 0.20

    print(f"{WHITE}Based on your dynamic capital injection of {GREEN}{format_rp(session_income)}{WHITE}, here is your directive:{RESET}\n")
    print(f"{GREEN}1. Core Capital Preservation (50%):{WHITE} Allocate {BOLD}{format_rp(def_line)}{RESET}{WHITE} to secure your perimeter.")
    print(f"   - {CYAN}{format_rp(liv_exp)}{WHITE} (40%) directly goes to mandatory operational living expenses.")
    print(f"   - {CYAN}{format_rp(eme_fund)}{WHITE} (10%) must be isolated in liquid high-yield emergency buffers.")
    print(f"{GREEN}2. Capital Wealth Aggression (50%):{WHITE} Inject {BOLD}{format_rp(att_line)}{RESET}{WHITE} into strategic asset vehicles.")
    print(f"   - {CYAN}{format_rp(stocks)}{WHITE} into high-liquidity Blue Chip monopolies via DCA framework.")
    print(f"   - {CYAN}{format_rp(funds)}{WHITE} into institutional managed automated Equity Mutual Funds.")
    print(f"   - {CYAN}{format_rp(bonds)}{WHITE} into sovereign Government Bonds as risk mitigation.")
    
    print(f"\n{GREEN}========================================================================={RESET}")
    print(f"{YELLOW}{BOLD}WARNING:{RESET} Dynamic session read complete. Deleting volatile records from memory...")
    print(f"{GREEN}========================================================================={RESET}")
    
    session_income = 0.0
    input(f"\n{WHITE}Memory wiped. Press Enter to return to main menu...{RESET}")

def menu_saving():
    while True:
        clear_screen()
        print(f"{GREEN}{BOLD}========================================={RESET}")
        print(f"{WHITE}{BOLD}          CASH FLOW RECORDING            {RESET}")
        print(f"{GREEN}{BOLD}========================================={RESET}")
        print(f"{GREEN}01.{WHITE} Record Cash Inflow")
        print(f"{GREEN}02.{WHITE} Record Cash Outflow")
        print(f"{GREEN}03.{WHITE} Edit Cash Flow")
        print(f"{GREEN}0.{WHITE} Back to Main Menu")
        print(f"{GREEN}========================================={RESET}")
        
        sub_choice = input(f"\n{GREEN}Select an action:{RESET} ").strip()
        
        if sub_choice == '01':
            clear_screen()
            print(f"{GREEN}{BOLD}[ RECORD INFLOW ]{RESET}\n")
            try:
                amt_input = input(f"{WHITE}Enter Amount: Rp {RESET}").strip().replace(".", "").replace(",", "")
                amount = float(amt_input)
                description = input(f"{WHITE}Source: {RESET}").strip()
                if description:
                    conn = sqlite3.connect('finance_azkury.db')
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO cash_flow (type, amount, description) VALUES ('INFLOW', ?, ?)", (amount, description))
                    conn.commit()
                    conn.close()
                    print(f"\n{GREEN}Inflow ledger entry saved permanently.{RESET}")
                else:
                    print(f"\n{YELLOW}Source field cannot be blank.{RESET}")
            except ValueError:
                print(f"\n{YELLOW}Invalid numerical matrix entry.{RESET}")
            input(f"\n{WHITE}Press Enter to continue...{RESET}")
            
        elif sub_choice == '02':
            clear_screen()
            print(f"{GREEN}{BOLD}[ RECORD OUTFLOW ]{RESET}\n")
            try:
                amt_input = input(f"{WHITE}Enter Amount: Rp {RESET}").strip().replace(".", "").replace(",", "")
                amount = float(amt_input)
                description = input(f"{WHITE}Outflow to: {RESET}").strip()
                if description:
                    conn = sqlite3.connect('finance_azkury.db')
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO cash_flow (type, amount, description) VALUES ('OUTFLOW', ?, ?)", (amount, description))
                    conn.commit()
                    conn.close()
                    print(f"\n{GREEN}Outflow ledger entry saved permanently.{RESET}")
                else:
                    print(f"\n{YELLOW}Outflow destination field cannot be blank.{RESET}")
            except ValueError:
                print(f"\n{YELLOW}Invalid numerical matrix entry.{RESET}")
            input(f"\n{WHITE}Press Enter to continue...{RESET}")
            
        elif sub_choice == '03':
            clear_screen()
            print(f"{GREEN}{BOLD}[ EDIT CASH FLOW MATRIX ]{RESET}\n")
            render_cash_flow_structure()
            
            target_input = input(f"\n{GREEN}Select edit (e.g., 1a, 2b): {RESET}").strip().lower()
            if not target_input or len(target_input) < 2:
                print(f"\n{YELLOW}Invalid formatting signature. Target missing layout properties.{RESET}")
                input()
                continue
                
            try:
                # Memisahkan angka ID di depan dan karakter tipe di belakang (e.g. 12a -> ID=12, type=a)
                prefix_char = target_input[-1]
                real_id = int(target_input[:-1])
                
                expected_type = "INFLOW" if prefix_char == 'a' else "OUTFLOW" if prefix_char == 'b' else None
                
                if not expected_type:
                    print(f"\n{YELLOW}Invalid modifier token. Use 'a' for Inflow or 'b' for Outflow.{RESET}")
                    input()
                    continue
                
                conn = sqlite3.connect('finance_azkury.db')
                cursor = conn.cursor()
                cursor.execute("SELECT id, type, amount, description FROM cash_flow WHERE id=? AND type=?", (real_id, expected_type))
                current_record = cursor.fetchone()
                
                if current_record:
                    print(f"\n{WHITE}Current Target Layout -> Type: {current_record[1]} | Desc: {current_record[3]}{RESET}")
                    
                    new_amt_str = input(f"{WHITE}Input new nominal (Leave empty to keep current): Rp {RESET}").strip().replace(".", "").replace(",", "")
                    new_amount = float(new_amt_str) if new_amt_str else current_record[2]
                    
                    desc_prompt = "New Source: " if expected_type == "INFLOW" else "New Outflow to: "
                    new_desc = input(f"{WHITE}{desc_prompt}{RESET}").strip()
                    if not new_desc:
                        new_desc = current_record[3]
                        
                    cursor.execute("UPDATE cash_flow SET amount=?, description=? WHERE id=?", (new_amount, new_desc, real_id))
                    conn.commit()
                    print(f"\n{GREEN}Database Overwrite: Cash Flow ID {target_input.upper()} updated successfully.{RESET}")
                else:
                    print(f"\n{YELLOW}Target Record signature mismatch. Modification rejected.{RESET}")
                conn.close()
            except (ValueError, IndexError):
                print(f"\n{YELLOW}Parsing error. Ensure structural criteria matched (ex: 1a).{RESET}")
            input(f"\n{WHITE}Press Enter to return...{RESET}")
            
        elif sub_choice == '0':
            break

def render_cash_flow_structure():
    conn = sqlite3.connect('finance_azkury.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, type, amount, description, timestamp FROM cash_flow ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()
    
    total_inflow = sum([r[2] for r in rows if r[1] == 'INFLOW'])
    total_outflow = sum([r[2] for r in rows if r[1] == 'OUTFLOW'])
    net_reserve = total_inflow - total_outflow
    
    # Visual Model Blueprint (Model Nomor 6)
    print(f"{GREEN}{BOLD}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f" {WHITE}{BOLD}PERMANENT CASH FLOW ARCHITECTURE BLUEPRINT{RESET}")
    print(f"{GREEN}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f"  {GREEN}[ TOTAL ACCUMULATED INFLOW: {format_rp(total_inflow)} ]{RESET}")
    print(f"{GREEN}               │{RESET}")
    print(f"{GREEN}               ▼{RESET}")
    print(f"  {YELLOW}[ TOTAL ACCUMULATED OUTFLOW: {format_rp(total_outflow)} ]{RESET}")
    print(f"{GREEN}               │{RESET}")
    print(f"{GREEN}               ▼ (Net Liquidity Reserve Pipeline Flow){RESET}")
    
    color_reserve = GREEN if net_reserve >= 0 else YELLOW
    print(f"  {color_reserve}[ NET LIQUIDITY RESERVE: {format_rp(net_reserve)} ]{RESET}")
    print(f"{GREEN}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    
    # Sektor Uang Masuk dengan New Suffix format (1a, 2a, dst)
    print(f"\n{GREEN}{BOLD}[ INFLOW HISTORY RECORDED (Prefix: ID + a) ]{RESET}")
    inflows = [r for r in rows if r[1] == 'INFLOW']
    if not inflows:
        print(f"  {WHITE}No cash injection records logged.{RESET}")
    for inf in inflows:
        print(f"  {GREEN}ID: {inf[0]}a{RESET} | {WHITE}Source: {inf[3]:<18} | Value: {GREEN}{format_rp(inf[2])}{RESET} | {WHITE}TS: {inf[4]}{RESET}")
        
    # Sektor Uang Keluar dengan New Suffix format (1b, 2b, dst)
    print(f"\n{YELLOW}{BOLD}[ OUTFLOW HISTORY RECORDED (Prefix: ID + b) ]{RESET}")
    outflows = [r for r in rows if r[1] == 'OUTFLOW']
    if not outflows:
        print(f"  {WHITE}No operational drainage logs found.{RESET}")
    for out in outflows:
        print(f"  {GREEN}ID: {out[0]}b{RESET} | {WHITE}Outflow to: {out[3]:<14} | Value: {YELLOW}{format_rp(out[2])}{RESET} | {WHITE}TS: {out[4]}{RESET}")

def menu_cash_flow():
    clear_screen()
    render_cash_flow_structure()
    input(f"\n{WHITE}End of structural cash archive trace. Press Enter to return...{RESET}")

def menu_debt():
    while True:
        clear_screen()
        print(f"{GREEN}{BOLD}========================================={RESET}")
        print(f"{WHITE}{BOLD}       DEBT & RECEIVABLE PROTOCOL        {RESET}")
        print(f"{GREEN}{BOLD}========================================={RESET}")
        print(f"{GREEN}A.{WHITE} Short-term Debt")
        print(f"{GREEN}B.{WHITE} Amortization (Repayments)")
        print(f"{GREEN}C.{WHITE} Edit Debt")
        print(f"{GREEN}D.{WHITE} Outstanding Receivable")
        print(f"{GREEN}E.{WHITE} Invoice Clearance")
        print(f"{GREEN}F.{WHITE} Edit Outstanding Receivable")
        print(f"{GREEN}0.{WHITE} Back to Main Mainframe")
        print(f"{GREEN}========================================={RESET}")
        
        sub_choice = input(f"{GREEN}Select action (A-F): {RESET}").strip().upper()
        
        if sub_choice == 'A':
            clear_screen()
            print(f"{GREEN}{BOLD}[ RECORD NEW SHORT-TERM DEBT ]{RESET}\n")
            try:
                amt_str = input(f"{WHITE}Debt: Rp {RESET}").strip().replace(".", "").replace(",", "")
                amount = float(amt_str)
                creditor = input(f"{WHITE}Creditor: {RESET}").strip()
                if creditor:
                    conn = sqlite3.connect('finance_azkury.db')
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO debt_ledger (creditor, amount) VALUES (?, ?)", (creditor, amount))
                    conn.commit()
                    conn.close()
                    print(f"\n{GREEN}Debt record updated under system matrix.{RESET}")
                else:
                    print(f"\n{YELLOW}Creditor name cannot be blank.{RESET}")
            except ValueError:
                print(f"\n{YELLOW}Invalid liability calculation numerical input.{RESET}")
            input(f"\n{WHITE}Press Enter to return...{RESET}")
            
        elif sub_choice == 'B':
            clear_screen()
            print(f"{GREEN}{BOLD}[ RECORD AMORTIZATION / REPAYMENT ]{RESET}\n")
            try:
                amt_str = input(f"{WHITE}Debt Repayments: Rp {RESET}").strip().replace(".", "").replace(",", "")
                amount = float(amt_str)
                creditor = input(f"{WHITE}Creditor: {RESET}").strip()
                if creditor:
                    conn = sqlite3.connect('finance_azkury.db')
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO repayment_ledger (creditor, amount) VALUES (?, ?)", (creditor, amount))
                    conn.commit()
                    conn.close()
                    print(f"\n{GREEN}Repayment matrix saved permanently to ledger.{RESET}")
                else:
                    print(f"\n{YELLOW}Creditor name cannot be blank.{RESET}")
            except ValueError:
                print(f"\n{YELLOW}Invalid repayment numerical calculation input.{RESET}")
            input(f"\n{WHITE}Press Enter to return...{RESET}")
            
        elif sub_choice == 'C':
            clear_screen()
            print(f"{GREEN}{BOLD}[ PROTOCOL C: DEBT MODIFICATION MATRIX ]{RESET}\n")
            render_debt_structure()
            
            target_id = input(f"\n{GREEN}Select edit (e.g., a1, b2): {RESET}").strip().lower()
            creditor_target = input(f"{WHITE}Creditor: {RESET}").strip()
            
            if not target_id or not creditor_target:
                print(f"\n{YELLOW}Input targeting fields cannot be null.{RESET}")
                input()
                continue
                
            try:
                prefix = target_id[0]
                real_id = int(target_id[1:])
                
                new_amt_str = input(f"{WHITE}Input nominal: Rp {RESET}").strip().replace(".", "").replace(",", "")
                new_amount = float(new_amt_str)
                
                conn = sqlite3.connect('finance_azkury.db')
                cursor = conn.cursor()
                
                if prefix == 'a':
                    cursor.execute("SELECT id FROM debt_ledger WHERE id=? AND creditor=?", (real_id, creditor_target))
                    if cursor.fetchone():
                        cursor.execute("UPDATE debt_ledger SET amount=? WHERE id=?", (new_amount, real_id))
                        conn.commit()
                        print(f"\n{GREEN}Database Overwrite: Debt ID {target_id} updated to {format_rp(new_amount)}{RESET}")
                    else:
                        print(f"\n{YELLOW}Target record signature mismatch. Modification rejected.{RESET}")
                elif prefix == 'b':
                    cursor.execute("SELECT id FROM repayment_ledger WHERE id=? AND creditor=?", (real_id, creditor_target))
                    if cursor.fetchone():
                        cursor.execute("UPDATE repayment_ledger SET amount=? WHERE id=?", (new_amount, real_id))
                        conn.commit()
                        print(f"\n{GREEN}Database Overwrite: Repayment ID {target_id} updated to {format_rp(new_amount)}{RESET}")
                    else:
                        print(f"\n{YELLOW}Target record signature mismatch. Modification rejected.{RESET}")
                else:
                    print(f"\n{YELLOW}Invalid prefix type. Select prefix 'a' or 'b'.{RESET}")
                conn.close()
            except (ValueError, IndexError):
                print(f"\n{YELLOW}Parsing error. Ensure formatting matches standard (ex: a1).{RESET}")
            input(f"\n{WHITE}Press Enter to return...{RESET}")

        elif sub_choice == 'D':
            clear_screen()
            print(f"{GREEN}{BOLD}[ RECORD NEW OUTSTANDING RECEIVABLE ]{RESET}\n")
            try:
                amt_str = input(f"{WHITE}Debt: Rp {RESET}").strip().replace(".", "").replace(",", "")
                amount = float(amt_str)
                debtor = input(f"{WHITE}Debtor: {RESET}").strip()
                if debtor:
                    conn = sqlite3.connect('finance_azkury.db')
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO receivable_ledger (debtor, amount) VALUES (?, ?)", (debtor, amount))
                    conn.commit()
                    conn.close()
                    print(f"\n{GREEN}Receivable matrix saved permanently to archive.{RESET}")
                else:
                    print(f"\n{YELLOW}Debtor name cannot be blank.{RESET}")
            except ValueError:
                print(f"\n{YELLOW}Invalid numerical asset input.{RESET}")
            input(f"\n{WHITE}Press Enter to return...{RESET}")

        elif sub_choice == 'E':
            clear_screen()
            print(f"{GREEN}{BOLD}[ RECORD INVOICE CLEARANCE / DEBTOR REPAYMENT ]{RESET}\n")
            try:
                amt_str = input(f"{WHITE}Debt: Rp {RESET}").strip().replace(".", "").replace(",", "")
                amount = float(amt_str)
                debtor = input(f"{WHITE}Debtor: {RESET}").strip()
                if debtor:
                    conn = sqlite3.connect('finance_azkury.db')
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO invoice_clearance_ledger (debtor, amount) VALUES (?, ?)", (debtor, amount))
                    conn.commit()
                    conn.close()
                    print(f"\n{GREEN}Invoice clearing event registered safely.{RESET}")
                else:
                    print(f"\n{YELLOW}Debtor name cannot be blank.{RESET}")
            except ValueError:
                print(f"\n{YELLOW}Invalid numerical allocation input.{RESET}")
            input(f"\n{WHITE}Press Enter to return...{RESET}")

        elif sub_choice == 'F':
            clear_screen()
            print(f"{GREEN}{BOLD}[ PROTOCOL F: RECEIVABLE MODIFICATION MATRIX ]{RESET}\n")
            render_debt_structure()
            
            target_id = input(f"\n{GREEN}Select edit (e.g., d1, e2): {RESET}").strip().lower()
            debtor_target = input(f"{WHITE}Debtor: {RESET}").strip()
            
            if not target_id or not debtor_target:
                print(f"\n{YELLOW}Input targeting fields cannot be null.{RESET}")
                input()
                continue
                
            try:
                prefix = target_id[0]
                real_id = int(target_id[1:])
                
                new_amt_str = input(f"{WHITE}Input nominal: Rp {RESET}").strip().replace(".", "").replace(",", "")
                new_amount = float(new_amt_str)
                
                conn = sqlite3.connect('finance_azkury.db')
                cursor = conn.cursor()
                
                if prefix == 'd':
                    cursor.execute("SELECT id FROM receivable_ledger WHERE id=? AND debtor=?", (real_id, debtor_target))
                    if cursor.fetchone():
                        cursor.execute("UPDATE receivable_ledger SET amount=? WHERE id=?", (new_amount, real_id))
                        conn.commit()
                        print(f"\n{GREEN}Database Overwrite: Receivable ID {target_id} updated to {format_rp(new_amount)}{RESET}")
                    else:
                        print(f"\n{YELLOW}Target record signature mismatch. Modification rejected.{RESET}")
                elif prefix == 'e':
                    cursor.execute("SELECT id FROM invoice_clearance_ledger WHERE id=? AND debtor=?", (real_id, debtor_target))
                    if cursor.fetchone():
                        cursor.execute("UPDATE invoice_clearance_ledger SET amount=? WHERE id=?", (new_amount, real_id))
                        conn.commit()
                        print(f"\n{GREEN}Database Overwrite: Clearance ID {target_id} updated to {format_rp(new_amount)}{RESET}")
                    else:
                        print(f"\n{YELLOW}Target record signature mismatch. Modification rejected.{RESET}")
                else:
                    print(f"\n{YELLOW}Invalid prefix type. Select prefix 'd' or 'e'.{RESET}")
                conn.close()
            except (ValueError, IndexError):
                print(f"\n{YELLOW}Parsing error. Ensure formatting matches standard (ex: d1).{RESET}")
            input(f"\n{WHITE}Press Enter to return...{RESET}")
            
        elif sub_choice == '0':
            break

def render_debt_structure():
    conn = sqlite3.connect('finance_azkury.db')
    cursor = conn.cursor()
    
    # Liabilities Queries
    cursor.execute("SELECT id, creditor, amount FROM debt_ledger")
    debts = cursor.fetchall()
    cursor.execute("SELECT id, creditor, amount FROM repayment_ledger")
    repayments = cursor.fetchall()
    
    # Assets / Receivables Queries
    cursor.execute("SELECT id, debtor, amount FROM receivable_ledger")
    receivables = cursor.fetchall()
    cursor.execute("SELECT id, debtor, amount FROM invoice_clearance_ledger")
    clearances = cursor.fetchall()
    
    conn.close()
    
    # Financial Calculation Logic
    total_debt_calc = sum([d[2] for d in debts])
    total_repay_calc = sum([r[2] for r in repayments])
    net_liability = total_debt_calc - total_repay_calc
    
    total_rec_calc = sum([rc[2] for rc in receivables])
    total_clear_calc = sum([cl[2] for cl in clearances])
    net_receivable = total_rec_calc - total_clear_calc
    
    # UI Component: Core Liability Blueprint
    print(f"{GREEN}{BOLD}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f" {WHITE}{BOLD}DEBT & LIABILITY ARCHITECTURE BLUEPRINT{RESET}")
    print(f"{GREEN}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f"  {YELLOW}[ TOTAL LIABILITY BALANCE: {format_rp(total_debt_calc)} ]{RESET}")
    print(f"{GREEN}               │{RESET}")
    print(f"{GREEN}               ▼{RESET}")
    print(f"  {GREEN}[ TOTAL LIQUID AMORTIZATION: {format_rp(total_repay_calc)} ]{RESET}")
    print(f"{GREEN}               │{RESET}")
    print(f"{GREEN}               ▼ (Net Outstanding Balance Flow Pipeline){RESET}")
    color_net = GREEN if net_liability <= 0 else YELLOW
    print(f"  {color_net}[ REMAINING OUTSTANDING DEBT: {format_rp(net_liability)} ]{RESET}")
    
    # UI Component: Core Receivable Blueprint
    print(f"{GREEN}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f" {WHITE}{BOLD}RECEIVABLE & ASSET MATRIX BLUEPRINT{RESET}")
    print(f"{GREEN}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f"  {CYAN}[ TOTAL ACTIVE RECEIVABLE: {format_rp(total_rec_calc)} ]{RESET}")
    print(f"{GREEN}               │{RESET}")
    print(f"{GREEN}               ▼{RESET}")
    print(f"  {GREEN}[ TOTAL INVOICE CLEARANCE: {format_rp(total_clear_calc)} ]{RESET}")
    print(f"{GREEN}               │{RESET}")
    print(f"{GREEN}               ▼ (Net Uncollected Asset Flow Pipeline){RESET}")
    color_rec = GREEN if net_receivable <= 0 else CYAN
    print(f"  {color_rec}[ REMAINING OUTSTANDING RECEIVABLE: {format_rp(net_receivable)} ]{RESET}")
    print(f"{GREEN}─────────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    
    # Data Tables Render Block
    print(f"\n{CYAN}{BOLD}[ DEBT BASE RECORDED (Prefix: a) ]{RESET}")
    if not debts:
        print(f"  {WHITE}No outstanding debt entries found.{RESET}")
    for d in debts:
        print(f"  {GREEN}ID: a{d[0]}{RESET} | {WHITE}Creditor: {d[1]:<15} | Value: {GREEN}{format_rp(d[2])}{RESET}")
        
    print(f"\n{CYAN}{BOLD}[ REPAYMENT / AMORTIZATION LOGS (Prefix: b) ]{RESET}")
    if not repayments:
        print(f"  {WHITE}No repayment entries logged in active buffer. Debt Repayments: 0{RESET}")
    for r in repayments:
        print(f"  {GREEN}ID: b{r[0]}{RESET} | {WHITE}Creditor: {r[1]:<15} | Value: {CYAN}{format_rp(r[2])}{RESET}")

    print(f"\n{YELLOW}{BOLD}[ INDIVIDUAL OUTSTANDING DEBT TRACKER ]{RESET}")
    creditor_map = {}
    for d in debts:
        c_name = d[1].strip().lower()
        creditor_map[c_name] = creditor_map.get(c_name, 0.0) + d[2]
    for r in repayments:
        c_name = r[1].strip().lower()
        creditor_map[c_name] = creditor_map.get(c_name, 0.0) - r[2]
        
    if not creditor_map:
        print(f"  {WHITE}Clear horizon. No outstanding debt vectors detected.{RESET}")
    else:
        for cred, balance in creditor_map.items():
            if balance > 0:
                print(f"  {WHITE}Creditor: {cred.upper():<15} ──► {YELLOW}Remaining Balance : {format_rp(balance)}{RESET}")
            elif balance == 0:
                print(f"  {WHITE}Creditor: {cred.upper():<15} ──► {GREEN}SETTLED / LUNAS{RESET}")
            else:
                print(f"  {WHITE}Creditor: {cred.upper():<15} ──► {CYAN}Overpaid/Surplus  : {format_rp(abs(balance))}{RESET}")

    # Receivables Data & Individual Tracking Output
    print(f"\n{GREEN}{BOLD}[ OUTSTANDING RECEIVABLE RECORDED (Prefix: d) ]{RESET}")
    if not receivables:
        print(f"  {WHITE}No receivable entries found.{RESET}")
    for rc in receivables:
        print(f"  {GREEN}ID: d{rc[0]}{RESET} | {WHITE}Debtor: {rc[1]:<17} | Value: {GREEN}{format_rp(rc[2])}{RESET}")

    print(f"\n{GREEN}{BOLD}[ INVOICE CLEARANCE LOGS (Prefix: e) ]{RESET}")
    if not clearances:
        print(f"  {WHITE}No clearance logs found. Invoice Clearance: 0{RESET}")
    for cl in clearances:
        print(f"  {GREEN}ID: e{cl[0]}{RESET} | {WHITE}Debtor: {cl[1]:<17} | Value: {CYAN}{format_rp(cl[2])}{RESET}")

    print(f"\n{YELLOW}{BOLD}[ INDIVIDUAL OUTSTANDING RECEIVABLE TRACKER ]{RESET}")
    debtor_map = {}
    for rc in receivables:
        d_name = rc[1].strip().lower()
        debtor_map[d_name] = debtor_map.get(d_name, 0.0) + rc[2]
    for cl in clearances:
        d_name = cl[1].strip().lower()
        debtor_map[d_name] = debtor_map.get(d_name, 0.0) - cl[2]

    if not debtor_map:
        print(f"  {WHITE}No uncollected external assets detected.{RESET}")
    else:
        for debt, balance in debtor_map.items():
            if balance > 0:
                print(f"  {WHITE}Debtor: {debt.upper():<17} ──► {CYAN}Outstanding Claim : {format_rp(balance)}{RESET}")
            elif balance == 0:
                print(f"  {WHITE}Debtor: {debt.upper():<17} ──► {GREEN}CLEARED / LUNAS{RESET}")
            else:
                print(f"  {WHITE}Debtor: {debt.upper():<17} ──► {YELLOW}Excessive Payment : {format_rp(abs(balance))}{RESET}")

def menu_check_debt():
    clear_screen()
    render_debt_structure()
    input(f"\n{WHITE}End of structural archive trace. Press Enter to return to main menu...{RESET}")

if __name__ == "__main__":
    init_db()
    main_menu()
