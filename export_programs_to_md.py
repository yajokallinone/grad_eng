# -*- coding: utf-8 -*-
"""
Script to export all 23 CMU Engineering Graduate Programs into a rich,
comprehensive Markdown document optimized for RAG / Knowledge Base in CMU Chatgen.
"""
import json
import os

SRC_JSON = r"d:\grad_eng\src\data\programs.json"
OUT_MD = r"d:\grad_eng\cmu_engineering_graduate_programs_handbook.md"

def clean_val(v):
    if v is None:
        return ""
    if isinstance(v, list):
        # Format bullet list or joined string
        items = [str(x).strip() for x in v if x is not None and str(x).strip()]
        return items
    return str(v).strip()

def format_as_text_or_bullets(v):
    items = clean_val(v)
    if isinstance(items, list):
        if len(items) == 1:
            return items[0]
        return "\n".join(f"- {it}" for it in items)
    return str(items)

def run_export():
    with open(SRC_JSON, 'r', encoding='utf-8') as f:
        programs = json.load(f)

    lines = []
    lines.append("# ข้อมูลหลักสูตรระดับบัณฑิตศึกษา (ป.โท - ป.เอก) คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่")
    lines.append("## คลังข้อมูลระเบียบการ ค่าธรรมเนียมการศึกษา โครงสร้างแผนการเรียน และเงื่อนไขคุณสมบัติผู้สมัคร (23 หลักสูตร)")
    lines.append("")
    lines.append("> **เอกสารทางการ:** รวบรวมข้อมูลหลักสูตรระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ ทั้ง 23 หลักสูตร สำหรับใช้เป็นฐานความรู้ (Knowledge Base) ในการให้คำปรึกษาและตอบคำถามการเข้าศึกษาต่อ ทุนการศึกษา และค่าธรรมเนียมการศึกษา")
    lines.append("> ")
    lines.append("> • **เว็บไซต์ทางการ:** https://admission.reg.cmu.ac.th/gpas/ (ระบบรับสมัครสำนักทะเบียน มช.)")
    lines.append("> • **ระบบค้นหาหลักสูตรคณะ:** /programs")
    lines.append("> • **หน่วยงานบริการการศึกษา:** คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ โทร. 053-944179 ต่อ 116 / 121")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ================= 1. SUMMARY TABLE =================
    lines.append("## 1. ตารางสรุปภาพรวมหลักสูตรระดับบัณฑิตศึกษาทั้งหมด 23 หลักสูตร")
    lines.append("")
    lines.append("| ลำดับ | ระดับปริญญา | ชื่อสาขาวิชา / หลักสูตร | ภาควิชา / สังกัด | จำนวนแผนการเรียน | รูปแบบการศึกษา | ค่าเทอมประมาณการ (บาท/เทอม) | เบอร์ติดต่อ |")
    lines.append("|:---:|:---:|---|---|:---:|---|---|---|")

    idx = 1
    for code, prog in programs.items():
        degree = prog.get('degree', '-')
        title = prog.get('title', '-')
        major = prog.get('major', '-')
        contact = prog.get('contact', '-')
        plans = prog.get('plans', [])
        plans_cnt = len(plans)
        
        study_types = set()
        fees = []
        for pl in plans:
            st = pl.get('study_type', '')
            if 'เสาร์' in st or 'พิเศษ' in st:
                study_types.add("ภาคพิเศษ (ส.-อา.)")
            elif 'ปกติ' in st or 'จ.-ศ.' in st:
                study_types.add("ภาคปกติ (จ.-ศ.)")
            elif st:
                study_types.add(st)
            
            f_val = pl.get('fee')
            if isinstance(f_val, list) and f_val:
                fees.append(str(f_val[0]))
            elif isinstance(f_val, str) and f_val:
                fees.append(f_val.split('\n')[0])

        study_type_str = ", ".join(sorted(list(study_types))) if study_types else "-"
        sample_fee = fees[0].replace('ภาคการศึกษาละ ', '').replace(' บาท', '') if fees else "-"
        if len(sample_fee) > 30:
            sample_fee = sample_fee[:28] + "..."

        lines.append(f"| {idx} | {degree} | **{title}** | {major} | {plans_cnt} แผน | {study_type_str} | {sample_fee} | {contact} |")
        idx += 1

    lines.append("")
    lines.append("---")
    lines.append("")

    # ================= 2. GROUP BY SPECIAL PROGRAM (WEEKEND / PART-TIME) =================
    lines.append("## 2. รวมหลักสูตร 'ภาคพิเศษ' (สำหรับคนทำงาน เรียนวันเสาร์-อาทิตย์ หรือนอกเวลาราชการ)")
    lines.append("")
    lines.append("หลักสูตรที่มีแผนการศึกษาแบบภาคพิเศษ (เสาร์–อาทิตย์) เหมาะสำหรับผู้ที่ทำงานประจำและต้องการศึกษาต่อในระดับปริญญาโท มีดังนี้:")
    lines.append("")

    for code, prog in programs.items():
        weekend_plans = [pl for pl in prog.get('plans', []) if any(k in str(pl.get('study_type', '')) for k in ['พิเศษ', 'เสาร์', 'นอกเวลา'])]
        if weekend_plans:
            lines.append(f"### • [{prog.get('degree')}] {prog.get('title')} ({prog.get('major')})")
            for wp in weekend_plans:
                pname = wp.get('plan_name', 'แผนการเรียน')
                stype = wp.get('study_type', '')
                fee_txt = format_as_text_or_bullets(wp.get('fee', '-'))
                date_txt = format_as_text_or_bullets(wp.get('date_study', 'เสาร์–อาทิตย์'))
                cred_txt = format_as_text_or_bullets(wp.get('credit', '-'))
                lines.append(f"  - **{pname}** ({stype})")
                lines.append(f"    - **วันเรียน:** {date_txt}")
                lines.append(f"    - **โครงสร้างหน่วยกิต:** {cred_txt}")
                lines.append(f"    - **ค่าธรรมเนียมการศึกษา:** {fee_txt}")
            lines.append("")

    lines.append("---")
    lines.append("")

    # ================= 3. COMPREHENSIVE DETAIL PER PROGRAM =================
    lines.append("## 3. ข้อมูลรายละเอียดหลักสูตรครบทั้ง 23 สาขาวิชา (ค่าเทอม แผนการเรียน คุณสมบัติผู้สมัคร)")
    lines.append("")

    p_num = 1
    for code, prog in programs.items():
        title = prog.get('title', '')
        title_en = prog.get('title_en', '')
        degree = prog.get('degree', '')
        degree_en = prog.get('degree_en', '')
        major = prog.get('major', '')
        major_en = prog.get('major_en', '')
        contact = prog.get('contact', '-')
        plans = prog.get('plans', [])

        lines.append(f"### หลักสูตรที่ {p_num}: [{degree}] {title}")
        lines.append(f"**ชื่อภาษาอังกฤษ:** {title_en} ({degree_en})  ")
        lines.append(f"**ภาควิชา / สังกัด:** {major} ({major_en})  ")
        lines.append(f"**เบอร์โทรศัพท์ติดต่อ:** {contact}  ")
        lines.append(f"**ลิงก์ดูรายละเอียดในเว็บไซต์:** `/programs/{code}`  ")
        lines.append(f"**จำนวนแผนการศึกษาที่เปิดรับ:** {len(plans)} แผนการเรียน")
        lines.append("")

        for p_idx, plan in enumerate(plans, 1):
            pname = plan.get('plan_name', f'แผนการเรียนที่ {p_idx}')
            pname_en = plan.get('plan_name_en', '')
            stype = plan.get('study_type', '-')
            stype_en = plan.get('study_type_en', '')
            credit = plan.get('credit', '-')
            credit_en = plan.get('credit_en', '')
            duration = plan.get('duration', '-')
            duration_en = plan.get('duration_en', '')
            date_study = plan.get('date_study', '-')
            date_study_en = plan.get('date_study_en', '')
            fee = plan.get('fee', '-')
            fee_en = plan.get('fee_en', '')
            qual = plan.get('qualification', '-')
            qual_en = plan.get('qualification_en', '')

            lines.append(f"#### แผนที่ {p_idx}: {pname} [{stype}]")
            if pname_en:
                lines.append(f"*English Title: {pname_en} ({stype_en})*  ")
            lines.append(f"- **รูปแบบการเรียน:** {stype}")
            lines.append(f"- **วันเวลาเรียน:** {format_as_text_or_bullets(date_study)}")
            lines.append(f"- **ระยะเวลาการศึกษาตลอดหลักสูตร:** {format_as_text_or_bullets(duration)}")
            lines.append(f"- **โครงสร้างหน่วยกิต:** {format_as_text_or_bullets(credit)}")
            
            lines.append("- **ค่าธรรมเนียมการศึกษา (ค่าเทอม):**")
            fee_items = clean_val(fee)
            if isinstance(fee_items, list):
                for fi in fee_items:
                    lines.append(f"  • {fi}")
            else:
                lines.append(f"  • {fee_items}")

            if fee_en:
                fee_en_items = clean_val(fee_en)
                if isinstance(fee_en_items, list):
                    for fei in fee_en_items:
                        lines.append(f"  *(EN: {fei})*")
                else:
                    lines.append(f"  *(EN: {fee_en_items})*")

            lines.append("- **คุณสมบัติและเงื่อนไขของผู้มีสิทธิ์สมัครเข้าศึกษา:**")
            qual_items = clean_val(qual)
            if isinstance(qual_items, list):
                for qi in qual_items:
                    lines.append(f"  • {qi}")
            else:
                lines.append(f"  • {qual_items}")

            if qual_en:
                qual_en_items = clean_val(qual_en)
                if isinstance(qual_en_items, list):
                    for qei in qual_en_items:
                        lines.append(f"  *(EN Requirement: {qei})*")
                elif qual_en_items:
                    lines.append(f"  *(EN Requirement: {qual_en_items})*")

            lines.append("")

        lines.append("---")
        lines.append("")
        p_num += 1

    # ================= 4. ADMISSION & SCHOLARSHIPS GENERAL INFO =================
    lines.append("## 4. ข้อมูลการรับสมัคร ทุนการศึกษา และข้อบังคับบัณฑิตศึกษา มหาวิทยาลัยเชียงใหม่")
    lines.append("")
    lines.append("### 4.1 ขั้นตอนและระบบการรับสมัคร (Admissions)")
    lines.append("- **ระบบรับสมัครทางการ:** สำนักทะเบียนและประมวลผล มหาวิทยาลัยเชียงใหม่ (CMU Reg GPAS)")
    lines.append("- **เว็บไซต์สมัครเรียนออนไลน์:** https://admission.reg.cmu.ac.th/gpas/")
    lines.append("- **เอกสารที่ต้องใช้ในการสมัครทั่วไป:**")
    lines.append("  1. ใบรายงานผลการศึกษา (Transcript) ระดับปริญญาตรี หรือปริญญาโท")
    lines.append("  2. สำเนาบัตรประชาชน / สำเนาหนังสือเดินทาง (สำหรับชาวต่างชาติ)")
    lines.append("  3. ผลการทดสอบความรู้ภาษาอังกฤษ (ตามเกณฑ์ของบัณฑิตวิทยาลัย มช.) เช่น CMU-eTEGS, TOEFL, IELTS, TOEIC")
    lines.append("  4. หนังสือรับรองประสบการณ์การทำงาน (สำหรับหลักสูตรหรือแผนการเรียนที่มีเงื่อนไขประสบการณ์)")
    lines.append("  5. โครงร่างงานวิจัยเบื้องต้น (Concept Proposal) สำหรับผู้สมัครระดับปริญญาเอก หรือปริญญาโท แผน 1")
    lines.append("")
    lines.append("### 4.2 ทุนการศึกษาระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช.")
    lines.append("1. **ทุน CMU Graduate Scholarship (CMUGS):**")
    lines.append("   - ทุนสนับสนุนการศึกษาระดับบัณฑิตศึกษาสำหรับผู้มีผลการเรียนดีเยี่ยม")
    lines.append("   - สนับสนุนค่าธรรมเนียมการศึกษาเต็มจำนวน หรือบางส่วน พร้อมค่าใช้จ่ายรายเดือน")
    lines.append("2. **ทุนผู้ช่วยสอนและผู้ช่วยวิจัย (TA / RA):**")
    lines.append("   - ทุนผู้ช่วยสอน (Teaching Assistant: TA) สำหรับช่วยปฏิบัติการและชั้นเรียน")
    lines.append("   - ทุนผู้ช่วยวิจัย (Research Assistant: RA) ภายใต้โครงการวิจัยของคณาจารย์และห้องปฏิบัติการ")
    lines.append("   - ดาวน์โหลดระเบียบการและใบสมัครได้ที่เมนู [/scholarships](/scholarships)")
    lines.append("")
    lines.append("### 4.3 โครงสร้างแผนการศึกษาปริญญาโท (ตามข้อบังคับ มช. บัณฑิตศึกษา 2566)")
    lines.append("- **แผน 1 แบบวิชาการ:** เน้นวิจัยล้วน ทำวิทยานิพนธ์ไม่น้อยกว่า 36 หน่วยกิต")
    lines.append("- **แผน 2 แบบวิชาการ:** เน้นวิจัยร่วมกับการศึกษากระบวนวิชา ทำวิทยานิพนธ์ไม่น้อยกว่า 12 หน่วยกิต รวมไม่น้อยกว่า 36 หน่วยกิต")
    lines.append("- **แผน 3 แบบวิชาชีพ:** เน้นศึกษากระบวนวิชาและค้นคว้าอิสระ (IS) 3-6 หน่วยกิต รวมไม่น้อยกว่า 36 หน่วยกิต")
    lines.append("")
    lines.append("### 4.4 โครงสร้างแผนการศึกษาปริญญาเอก")
    lines.append("- **แผน 1 (วิจัยล้วน):**")
    lines.append("  - ผู้เข้าศึกษาที่จบปริญญาโท: ทำวิทยานิพนธ์ไม่น้อยกว่า 48 หน่วยกิต")
    lines.append("  - ผู้เข้าศึกษาที่จบปริญญาตรี (เกียรตินิยม/ผลการเรียนดีมาก): ทำวิทยานิพนธ์ไม่น้อยกว่า 72 หน่วยกิต")
    lines.append("- **แผน 2 (วิจัยและศึกษากระบวนวิชา):**")
    lines.append("  - ผู้เข้าศึกษาที่จบปริญญาโท: ทำวิทยานิพนธ์ 36 หน่วยกิต + ศึกษากระบวนวิชา 12 หน่วยกิต")
    lines.append("  - ผู้เข้าศึกษาที่จบปริญญาตรี: ทำวิทยานิพนธ์ 48 หน่วยกิต + ศึกษากระบวนวิชา 24 หน่วยกิต")
    lines.append("")

    content = "\n".join(lines)
    with open(OUT_MD, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Exported successfully to {OUT_MD}")
    print(f"File size: {len(content.encode('utf-8')):,} bytes ({len(lines)} lines)")

if __name__ == '__main__':
    run_export()
