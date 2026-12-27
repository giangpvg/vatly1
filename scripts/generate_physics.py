"""Generate reproducible practice exams inspired by the supplied PDFs."""
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = 8.315
TITLES = {
    '01': 'Động học chất điểm',
    '02': 'Công, năng lượng và lò xo',
    '03': 'Chuyển động quay của vật rắn',
    '04': 'Khí lý tưởng và các quá trình',
    '05': 'Nguyên lý nhiệt động lực học',
    '06': 'Định luật Newton và các lực cơ học',
    '07': 'Động lượng, va chạm và khối tâm',
}
SLUGS = {'01': 'Dong-hoc', '02': 'Cong-nang-luong', '03': 'Vat-ran-quay',
         '04': 'Khi-ly-tuong', '05': 'Nhiet-dong-luc-hoc',
         '06': 'Dinh-luat-Newton', '07': 'Dong-luong-va-cham'}


def fmt(value):
    return f'{value:.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def question_builders(exam_number):
    rows = []

    def add(kind, chapter, prompt, answer, distractors, explanation, section=2, **verification):
        options = [answer, *distractors]
        assert len(options) == len(set(options)) == 4, (kind, options)
        random.Random(899 + (exam_number - 1) * 100 + len(rows)).shuffle(options)
        rows.append(dict(kind=kind, chapter=chapter, prompt=prompt, options=options,
                         answer=options.index(answer), explanation=explanation,
                         section=section, exam=exam_number, sourceNumber=len(rows) + 1,
                         verification=verification))

    def numeric(kind, chapter, prompt, value, unit, explanation, alternatives=None, **parameters):
        alternatives = alternatives if alternatives is not None else [value / 2, value * 2, -value]
        add(kind, chapter, prompt, f'{fmt(value)} {unit}',
            [f'{fmt(v)} {unit}' for v in alternatives], explanation,
            value=value, unit=unit, parameters=parameters)

    return rows, add, numeric


def create_exam(variant):
    rows, add, numeric = question_builders(variant + 1)
    # The order mirrors the 25 archetypes in the reference, using new data.
    m, k, v = [(0.2, 80, 0.6), (0.25, 100, 0.8), (0.16, 64, 1.2)][variant]
    amplitude = v * math.sqrt(m / k) * 100
    numeric('spring_amplitude', '02',
            rf'Lò xo lý tưởng có $k={fmt(k)}$ N/m gắn với vật khối lượng ${fmt(m * 1000)}$ g trên mặt phẳng ngang không ma sát. Tại vị trí lò xo không biến dạng, truyền cho vật tốc độ ${fmt(v * 100)}$ cm/s dọc trục lò xo. Độ biến dạng cực đại là bao nhiêu?',
            amplitude, 'cm',
            rf'Đổi $m={fmt(m)}$ kg, $v_0={fmt(v)}$ m/s. Bảo toàn cơ năng: $\frac12mv_0^2=\frac12kA^2$. Suy ra $A=v_0\sqrt{{m/k}}={fmt(amplitude / 100)}$ m $={fmt(amplitude)}$ cm. Không nhầm cm/s với m/s.', m=m, k=k, v=v)

    x0, b, t = [(4, 1.2, 4), (6, 0.8, 5), (2, 1.5, 3)][variant]
    avg = -b * t * t
    numeric('average_velocity', '01',
            rf'Chất điểm chuyển động trên trục $Ox$ theo phương trình $x={fmt(x0)}-{fmt(b)}t^3$ (m, s). Vận tốc trung bình từ $t=0$ đến $t={t}$ s bằng bao nhiêu?',
            avg, 'm/s',
            rf'$\bar v=\frac{{x({t})-x(0)}}{{{t}-0}}=\frac{{-{fmt(b)}\cdot {t}^3}}{{{t}}}={fmt(avg)}$ m/s. Đây là độ dời chia thời gian, không phải vận tốc tức thời $v=-3bt^2$.',
            alternatives=[-avg, 3 * avg, avg / 2], x0=x0, b=b, t=t)

    temp, vi, vf = [(320, 12, 24), (360, 10, 15), (300, 8, 16)][variant]
    final_t = temp * (vi / vf) ** 0.4
    numeric('adiabatic_temperature', '04',
            rf'Khí $N_2$ lý tưởng giãn nở đoạn nhiệt thuận nghịch từ $T_1={temp}$ K, $V_1={vi}$ lít đến $V_2={vf}$ lít. Bỏ qua kích thích dao động phân tử, lấy $\gamma=7/5$. Nhiệt độ cuối xấp xỉ bằng bao nhiêu?',
            final_t, 'K',
            rf'Dùng $TV^{{\gamma-1}}=\mathrm{{const}}$, suy ra $T_2=T_1(V_1/V_2)^{{0.4}}={temp}({vi}/{vf})^{{0.4}}\approx {fmt(final_t)}$ K. Giãn nở đoạn nhiệt làm khí lạnh đi.',
            alternatives=[temp, temp * vf / vi, temp * vi / vf], temp=temp, vi=vi, vf=vf)

    k, xi, xf = [(500, 0.1, 0.06), (800, 0.08, 0.04), (400, 0.12, 0.06)][variant]
    work = k * (xi * xi - xf * xf) / 2
    numeric('spring_work', '02',
            rf'Lò xo có độ cứng $k={k}$ N/m. Khi độ dãn giảm từ ${fmt(xi * 100)}$ cm xuống ${fmt(xf * 100)}$ cm, công của lực đàn hồi là bao nhiêu?',
            work, 'J',
            rf'Công lực đàn hồi $A=U_1-U_2=\frac12k(x_1^2-x_2^2)=\frac12\cdot{k}({fmt(xi)}^2-{fmt(xf)}^2)={fmt(work)}$ J. Công dương vì thế năng đàn hồi giảm.', k=k, xi=xi, xf=xf)

    hot, cold = [(800, 320), (1000, 300), (750, 450)][variant]
    eta = 100 * (1 - cold / hot)
    numeric('carnot', '05',
            rf'Động cơ Carnot hoạt động giữa nguồn nóng ${hot}$ K và nguồn lạnh ${cold}$ K. Hiệu suất lý tưởng bằng bao nhiêu?',
            eta, '%',
            rf'$\eta_C=1-T_l/T_n=1-{cold}/{hot}={fmt(eta / 100)}={fmt(eta)}\%$. Công thức dùng nhiệt độ tuyệt đối Kelvin.',
            alternatives=[100 - eta, eta / 2, 100 * cold / (hot + cold)], hot=hot, cold=cold)

    m, h = [(0.4, 3), (0.25, 8), (0.6, 5)][variant]
    energy = m * 10 * h
    numeric('free_fall_energy', '02',
            rf'Thả rơi vật khối lượng ${fmt(m * 1000)}$ g từ độ cao ${h}$ m. Bỏ qua lực cản, lấy $g=10$ m/s², mốc thế năng tại mặt đất. Cơ năng của vật khi ở độ cao $h/2$ là bao nhiêu?',
            energy, 'J',
            rf'Cơ năng bảo toàn: $E=mgh={fmt(m)}\cdot10\cdot{h}={fmt(energy)}$ J. Ở $h/2$, thế năng và động năng đều bằng $E/2$ nhưng tổng vẫn là $E$.',
            alternatives=[energy / 2, energy * 2, energy * 1000], m=m, h=h)

    conceptual = [
        ('Thành phần pháp tuyến của gia tốc trong chuyển động cong đặc trưng trực tiếp cho sự thay đổi nào?',
         'Hướng của vectơ vận tốc.', ['Độ lớn của vận tốc.', 'Khối lượng của vật.', 'Độ lớn của vectơ vị trí.'],
         r'Gia tốc pháp tuyến $a_n=v^2/\rho$ vuông góc với vận tốc và làm thay đổi hướng vận tốc. Gia tốc tiếp tuyến làm thay đổi tốc độ.'),
        ('Một vật chuyển động tròn đều. Phát biểu nào về gia tốc của vật là đúng?',
         'Gia tốc khác không và hướng vào tâm quỹ đạo.', ['Gia tốc bằng không vì tốc độ không đổi.', 'Gia tốc luôn cùng chiều vận tốc.', 'Gia tốc hướng ra xa tâm quỹ đạo.'],
         r'Tốc độ không đổi nên $a_t=0$, nhưng hướng vận tốc đổi liên tục nên $a_n=v^2/r>0$ hướng vào tâm.'),
        ('Trong chuyển động cong, thành phần gia tốc nào trực tiếp làm thay đổi độ lớn của vận tốc?',
         'Thành phần tiếp tuyến.', ['Thành phần pháp tuyến.', 'Cả hai thành phần luôn bằng không.', 'Chỉ thành phần hướng về gốc tọa độ.'],
         r'$a_t=dv/dt$ với $v$ là tốc độ. Thành phần pháp tuyến chỉ làm đổi hướng vận tốc.'),
    ][variant]
    add('normal_acceleration', '01', *conceptual, section=1)

    mass, v1, v2 = [(600, 18, 54), (400, 36, 72), (500, 18, 36)][variant]
    work = mass * 1000 / 2 * ((v2 / 3.6) ** 2 - (v1 / 3.6) ** 2)
    numeric('train_work', '02',
            rf'Đoàn tàu khối lượng ${mass}$ tấn tăng tốc từ ${v1}$ km/h lên ${v2}$ km/h trên đường ngang. Công của hợp lực tác dụng lên tàu bằng bao nhiêu?',
            work / 1e6, 'MJ',
            rf'Đổi $m={mass * 1000}$ kg, $v_1={fmt(v1 / 3.6)}$ m/s, $v_2={fmt(v2 / 3.6)}$ m/s. Định lý động năng: $A=\frac12m(v_2^2-v_1^2)={fmt(work / 1e6)}\cdot10^6$ J $={fmt(work / 1e6)}$ MJ. Đây là công hợp lực, không riêng công lực kéo.',
            mass=mass, v1=v1, v2=v2)

    n, pressure, volume = [(2, 2, 24), (3, 2.5, 30), (1.5, 1.2, 36)][variant]
    celsius = pressure * 101325 * volume / 1000 / (n * R) - 273.15
    numeric('ideal_gas_temperature', '04',
            rf'${fmt(n)}$ mol khí lý tưởng có áp suất ${fmt(pressure)}$ atm và thể tích ${volume}$ lít. Lấy $1$ atm $=101325$ Pa, $R=8{{,}}315$ J/(mol·K). Nhiệt độ của khí xấp xỉ bao nhiêu °C?',
            celsius, '°C',
            rf'$T=pV/(nR)={fmt(pressure)}\cdot101325\cdot{fmt(volume / 1000)}/({fmt(n)}\cdot8.315)\approx {fmt(celsius + 273.15)}$ K. Suy ra $t=T-273.15\approx {fmt(celsius)}$ °C. Phải đổi lít sang m³ và atm sang Pa.',
            alternatives=[celsius + 273.15, celsius / 2, celsius + 100], n=n, pressure=pressure, volume=volume)

    inertia, omega = [(3, 12), (1.5, 20), (4, 15)][variant]
    energy = inertia * omega * omega / 2
    numeric('rotational_energy', '03',
            rf'Vật rắn quay quanh trục cố định với mômen quán tính $I={fmt(inertia)}$ kg·m² và tốc độ góc ${omega}$ rad/s. Động năng quay bằng bao nhiêu?',
            energy, 'J',
            rf'$K_q=\frac12I\omega^2=\frac12\cdot{fmt(inertia)}\cdot{omega}^2={fmt(energy)}$ J. Không dùng $I\omega$ vì đó là mômen động lượng đối với trục quay.', inertia=inertia, omega=omega)

    mass, radius, alpha = [(4, 0.5, 8), (3, 0.4, 10), (5, 0.6, 4)][variant]
    torque = mass * radius ** 2 * alpha / 2
    numeric('torque', '03',
            rf'Đĩa tròn đồng chất có khối lượng ${mass}$ kg, bán kính ${fmt(radius)}$ m quay quanh trục cố định qua tâm, vuông góc mặt đĩa với gia tốc góc ${alpha}$ rad/s². Cho $I=\frac12MR^2$. Độ lớn mômen hợp lực bằng bao nhiêu?',
            torque, 'N·m',
            rf'$I=\frac12MR^2={fmt(mass * radius ** 2 / 2)}$ kg·m². Mômen hợp lực $\tau=I\alpha={fmt(mass * radius ** 2 / 2)}\cdot{alpha}={fmt(torque)}$ N·m. Cần phân biệt khối lượng $M$ với mômen lực.', mass=mass, radius=radius, alpha=alpha)

    heat = [3600, 2800, 5400][variant]
    add('cyclic_work', '05',
        rf'Một hệ khí thực hiện chu trình kín theo chiều kim đồng hồ trên đồ thị $p$–$V$, với $V$ trên trục ngang và $p$ trên trục đứng. Độ lớn nhiệt lượng tổng cộng trao đổi trong chu trình là ${heat}$ J. Kết luận nào đúng?',
        f'Hệ thực hiện công {heat} J.',
        [f'Hệ nhận công {heat} J.', f'Nội năng tăng {heat} J.', 'Công cả chu trình bằng không.'],
        rf'Chu trình kín có $\Delta U=0$. Với $Q=\Delta U+A$, suy ra $Q=A$. Chu trình thuận chiều kim đồng hồ trên đồ thị $p$–$V$ cho $A>0$ nên hệ nhận nhiệt tổng cộng và thực hiện công ${heat}$ J.',
        heat=heat)

    friction = [
        ('Công của lực ma sát trượt khi một vật trượt trên mặt phẳng cố định nói chung có đặc điểm nào?',
         'Phụ thuộc vào đường đi của vật.', ['Chỉ phụ thuộc điểm đầu và điểm cuối.', 'Luôn dương.', 'Luôn bằng không.'],
         r'Với lực ma sát trượt có độ lớn không đổi trên mặt phẳng cố định, $A_{ms}=-\mu Ns$. Công phụ thuộc quãng đường $s$, vì vậy lực ma sát trượt không phải lực thế.'),
        ('Trên mặt phẳng ngang cố định, cùng một vật trượt giữa hai điểm theo hai đường có độ dài khác nhau; hệ số ma sát không đổi. Kết luận nào đúng?',
         'Đường dài hơn có công ma sát âm với độ lớn lớn hơn.', ['Công ma sát trên hai đường luôn bằng nhau.', 'Đường dài hơn có công ma sát dương.', 'Công ma sát chỉ do độ cao hai đầu quyết định.'],
         r'$N=mg$ và $A_{ms}=-\mu mgs$. Quãng đường càng dài thì độ lớn công cản càng lớn. Giả sử vật trượt suốt đường và mặt phẳng đứng yên.'),
        ('Trong các lực sau, lực nào không phải là lực thế?',
         'Lực ma sát trượt.', ['Trọng lực gần mặt đất.', 'Lực đàn hồi của lò xo lý tưởng.', 'Lực hấp dẫn Newton.'],
         'Lực thế có công chỉ phụ thuộc hai đầu quỹ đạo. Công ma sát trượt phụ thuộc đường đi nên không thể gán cho nó một thế năng chỉ phụ thuộc vị trí.'),
    ][variant]
    add('friction', '02', *friction, section=1)

    a, c, d, t = [(2, 7, 3, 2), (3, 4, 2, 1), (1.5, 8, 5, 2)][variant]
    velocity = rf'$\vec v={fmt(2 * a * t)}\vec i-{d}\vec j$ cm/s'
    add('vector_velocity', '01',
        rf'Chất điểm có vectơ vị trí $\vec r={fmt(a)}t^2\vec i+({c}-{d}t)\vec j$ (cm, s). Vectơ vận tốc tại $t={t}$ s là gì?',
        velocity,
        [rf'$\vec v={fmt(a * t)}\vec i-{d}\vec j$ cm/s', rf'$\vec v={fmt(2 * a * t)}\vec i+{d}\vec j$ cm/s', rf'$\vec v={fmt(2 * a * t)}\vec i-{2 * d}\vec j$ cm/s'],
        rf'Lấy đạo hàm theo từng thành phần: $\vec v=d\vec r/dt={fmt(2 * a)}t\vec i-{d}\vec j$. Thay $t={t}$ s được {velocity}. Đơn vị vị trí là cm nên vận tốc là cm/s.',
        a=a, c=c, d=d, t=t)

    state = [
        ('Khí lý tưởng đi từ trạng thái 1 đến trạng thái 2 theo hai quá trình khác nhau. Đại lượng nào chắc chắn như nhau?',
         'Độ biến thiên nội năng.', ['Nhiệt lượng trao đổi.', 'Công khí thực hiện.', 'Cả nhiệt lượng và công.'],
         r'Nội năng là hàm trạng thái. Với khí lý tưởng, $\Delta U=nC_V(T_2-T_1)$ chỉ phụ thuộc hai trạng thái. Nhiệt và công phụ thuộc quá trình.'),
        ('Một lượng khí lý tưởng trở về đúng trạng thái ban đầu sau một chu trình. Đại lượng nào bằng không?',
         'Độ biến thiên nội năng cả chu trình.', ['Tổng nhiệt lượng trao đổi luôn bằng không.', 'Tổng công luôn bằng không.', 'Nhiệt lượng nhận từ nguồn nóng luôn bằng không.'],
         r'$U$ là hàm trạng thái nên trở về trạng thái đầu cho $\Delta U=0$. Nhiệt và công cả chu trình vẫn có thể khác không và thỏa mãn $Q=A$.'),
        ('Với một lượng khí lý tưởng xác định và nhiệt dung không đổi, nội năng phụ thuộc vào đại lượng nào?',
         'Nhiệt độ tuyệt đối của khí.', ['Chỉ thể tích của khí.', 'Chỉ áp suất của khí.', 'Độ dài đường đi trên đồ thị p–V.'],
         r'Mô hình khí lý tưởng có $U=nC_VT$ cộng một hằng số mốc. Với lượng khí và loại khí cố định, nội năng chỉ phụ thuộc nhiệt độ.'),
    ][variant]
    add('state_function', '05', *state, section=1)

    a, b, t1, t2 = [(80, 3, 1, 3), (100, 4, 2, 4), (90, 2, 1, 4)][variant]
    average = a - b * (t1 + t2)
    numeric('average_angular_speed', '03',
            rf'Đĩa quay có tọa độ góc $\theta={a}t-{b}t^2$ (rad, s). Trong khoảng từ ${t1}$ s đến ${t2}$ s, vật quay theo một chiều. Tốc độ góc trung bình bằng bao nhiêu?',
            average, 'rad/s',
            rf'$\omega={a}-{2 * b}t>0$ trên khoảng đang xét nên tốc độ góc trung bình bằng $\Delta\theta/\Delta t={a}-{b}({t1}+{t2})={average}$ rad/s. Nếu đảo chiều phải dùng tổng góc quay, không dùng trực tiếp độ dời góc.',
            alternatives=[a, a - 2 * b * t1, a - 2 * b * t2], a=a, b=b, t1=t1, t2=t2)

    qhot, qcold = [(500, 350), (800, 600), (900, 540)][variant]
    eta = 100 * (qhot - qcold) / qhot
    numeric('engine_efficiency', '05',
            rf'Mỗi chu trình, động cơ nhận ${qhot}$ J từ nguồn nóng và thải ${qcold}$ J cho nguồn lạnh. Hiệu suất của động cơ bằng bao nhiêu?',
            eta, '%',
            rf'Công có ích $A=Q_n-Q_l={qhot}-{qcold}={qhot - qcold}$ J. Hiệu suất $\eta=A/Q_n=({qhot}-{qcold})/{qhot}={fmt(eta)}\%$. Mẫu số là nhiệt nhận từ nguồn nóng.',
            alternatives=[100 - eta, 100 * (qhot - qcold) / qcold, eta / 2], qhot=qhot, qcold=qcold)

    k, x = [(400, 0.03), (200, 0.04), (600, 0.02)][variant]
    potential = k * x * x / 2 * 1000
    numeric('spring_potential', '02',
            rf'Lò xo lý tưởng có độ cứng ${k}$ N/m bị nén ${fmt(x * 100)}$ cm. Chọn thế năng bằng không khi lò xo không biến dạng. Thế năng đàn hồi bằng bao nhiêu?',
            potential, 'mJ',
            rf'$U=\frac12kx^2=\frac12\cdot{k}\cdot{fmt(x)}^2={fmt(potential / 1000)}$ J $={fmt(potential)}$ mJ. Thế năng đều không âm khi nén hoặc dãn.', k=k, x=x)

    a, b, theta0 = [(4, 3, 2), (6, 4, 7), (8, 5, 3)][variant]
    formula = rf'$\theta={a // 2}t^2-{b}t+{theta0}$ rad'
    add('angular_position', '03',
        rf'Vật rắn có vận tốc góc $\omega_z={a}t-{b}$ (rad/s), với $t$ tính bằng giây và $\theta(0)={theta0}$ rad. Phương trình tọa độ góc là gì?',
        formula,
        [rf'$\theta={a}t^2-{b}t+{theta0}$ rad', rf'$\theta={a // 2}t^2-{b}t-{theta0}$ rad', rf'$\theta={a // 2}t^2+{b}t+{theta0}$ rad'],
        rf'Tích phân $d\theta/dt={a}t-{b}$ cho $\theta={a // 2}t^2-{b}t+C$. Điều kiện đầu cho $C={theta0}$, vậy {formula}. Khi tích phân $at$, hệ số phải là $a/2$.', a=a, b=b, theta0=theta0)

    p1, v1, v2 = [(1.5e5, 600, 200), (2.4e5, 800, 200), (1.2e5, 900, 300)][variant]
    pressure = p1 * v1 / v2
    numeric('isothermal_pressure', '04',
            rf'Nén đẳng nhiệt một lượng khí lý tưởng từ thể tích ${v1}$ cm³, áp suất ${fmt(p1 / 1000)}$ kPa xuống còn ${v2}$ cm³. Áp suất cuối bằng bao nhiêu?',
            pressure / 1000, 'kPa',
            rf'Đẳng nhiệt với lượng khí không đổi: $p_1V_1=p_2V_2$. Suy ra $p_2=p_1V_1/V_2={fmt(p1 / 1000)}\cdot{v1}/{v2}={fmt(pressure / 1000)}$ kPa. Hai thể tích cùng đơn vị nên có thể lấy tỉ số trực tiếp.',
            alternatives=[p1 / 1000, p1 * v2 / v1 / 1000, 2 * pressure / 1000], p1=p1, v1=v1, v2=v2)

    n, t1, t2 = [(1, 300, 500), (2, 280, 340), (1.5, 320, 400)][variant]
    heat = n * 3.5 * R * (t2 - t1)
    numeric('isobaric_heat', '05',
            rf'${fmt(n)}$ mol khí lý tưởng lưỡng nguyên tử được nung nóng đẳng áp từ ${t1}$ K đến ${t2}$ K. Bỏ qua kích thích dao động, lấy $C_p=7R/2$, $R=8{{,}}315$ J/(mol·K). Khí nhận nhiệt lượng xấp xỉ bao nhiêu?',
            heat, 'J',
            rf'$Q=nC_p\Delta T={fmt(n)}\cdot\frac72\cdot8.315\cdot({t2}-{t1})={fmt(heat)}$ J. Đẳng áp dùng $C_p$, không dùng $C_V=5R/2$. Do nhiệt độ tăng nên $Q>0$.',
            alternatives=[n * 2.5 * R * (t2 - t1), n * R * (t2 - t1), 2 * heat], n=n, t1=t1, t2=t2)

    a, b, t = [(3, 8, 1), (2, 11, 2), (4, 10, 1)][variant]
    omega = 2 * a * t - b
    numeric('instant_angular_speed', '03',
            rf'Đĩa quay có tọa độ góc $\theta={a}t^2-{b}t+2$ (rad, s). Tốc độ góc tại $t={t}$ s bằng bao nhiêu?',
            abs(omega), 'rad/s',
            rf'Vận tốc góc $\omega=d\theta/dt={2 * a}t-{b}$, nên $\omega({t})={omega}$ rad/s. Tốc độ góc là độ lớn $|\omega|={abs(omega)}$ rad/s và luôn không âm.',
            alternatives=[omega, 2 * abs(omega), -2 * abs(omega)], a=a, b=b, t=t)

    fx, fy, sx, sy = [(12, 16, 3, 4), (15, 20, 4, 2), (25, 10, 2, 4)][variant]
    work = fx * sx + fy * sy
    numeric('dot_product_work', '02',
            rf'Lực không đổi $\vec F={fx}\vec i+{fy}\vec j$ N làm vật dịch chuyển $\vec s={sx}\vec i+{sy}\vec j$ m. Công của lực bằng bao nhiêu?',
            work, 'J',
            rf'$A=\vec F\cdot\vec s=F_xs_x+F_ys_y={fx}\cdot{sx}+{fy}\cdot{sy}={work}$ J. Phải lấy tích vô hướng, không nhân độ lớn hai vectơ nếu chưa xét góc giữa chúng.',
            alternatives=[fx * sx, fy * sy, 2 * work], fx=fx, fy=fy, sx=sx, sy=sy)

    definitions = [
        ('Vận tốc góc trung bình trong khoảng thời gian từ t₁ đến t₂ được định nghĩa thế nào?',
         r'$\bar\omega=(\theta_2-\theta_1)/(t_2-t_1)$.', [r'$\bar\omega=d\theta/dt$ tại mọi thời điểm.', r'$\bar\omega=(\omega_2-\omega_1)/(t_2-t_1)$.', r'$\bar\omega=\theta_1+\theta_2$.'],
         r'Vận tốc góc trung bình bằng độ dời góc chia khoảng thời gian. Đạo hàm $d\theta/dt$ là vận tốc góc tức thời; $\Delta\omega/\Delta t$ là gia tốc góc trung bình.'),
        ('Một bánh xe quay rồi đổi chiều trong khoảng khảo sát. Đại lượng nào bằng độ dời góc chia khoảng thời gian?',
         'Vận tốc góc trung bình.', ['Tốc độ góc trung bình luôn không âm.', 'Gia tốc góc tức thời.', 'Mômen động lượng.'],
         r'$\bar\omega=\Delta\theta/\Delta t$ có thể mang dấu hoặc bằng không. Tốc độ góc trung bình bằng tổng góc quay chia thời gian nên khác $|\bar\omega|$ nếu có đổi chiều.'),
        ('Gia tốc góc trung bình của một vật rắn quay được xác định bằng biểu thức nào?',
         r'$\bar\alpha=(\omega_2-\omega_1)/(t_2-t_1)$.', [r'$\bar\alpha=(\theta_2-\theta_1)/(t_2-t_1)$.', r'$\bar\alpha=\omega_1+\omega_2$.', r'$\bar\alpha=I\omega$.'],
         r'Gia tốc góc trung bình là độ biến thiên vận tốc góc trên một đơn vị thời gian, đơn vị rad/s². Độ dời góc chia thời gian là vận tốc góc trung bình.'),
    ][variant]
    add('angular_definition', '03', *definitions, section=1)

    ax, by, cy = [(2, 6, 8), (4, 8, 64), (3, 12, 54)][variant]
    linear, cubic = by / ax, cy / ax ** 3
    correct = rf'$y={fmt(linear)}x-{fmt(cubic)}x^3$'
    add('trajectory', '01',
        rf'Chất điểm có $\vec r={ax}t\vec i+({by}t-{cy}t^3)\vec j$ (cm, s). Khi $x,y$ đo bằng cm, phương trình quỹ đạo là gì?',
        correct,
        [rf'$y={by}x-{cy}x^3$', rf'$y={fmt(linear)}x+{fmt(cubic)}x^3$', rf'$y={fmt(linear)}x^2-{fmt(cubic)}x^3$'],
        rf'Từ $x={ax}t$ suy ra $t=x/{ax}$. Thay vào $y={by}t-{cy}t^3$ được $y=({by}/{ax})x-({cy}/{ax}^3)x^3$, tức {correct}. Cần chia hệ số bậc ba cho ${ax}^3$, không phải ${ax}$.',
        ax=ax, by=by, cy=cy)
    assert len(rows) == 25
    return rows


def create_supplement():
    rows, add, numeric = question_builders(4)
    add('newton_inertia', '06',
        'Trong hệ quy chiếu quán tính, một vật đang chuyển động có hợp lực bằng không. Kết luận nào đúng?',
        'Vật tiếp tục chuyển động thẳng đều.',
        ['Vật lập tức dừng lại.', 'Vật luôn chuyển động tròn đều.', 'Vật tiếp tục tăng tốc.'],
        r'Theo định luật I Newton, khi $\sum\vec F=0$ thì $\vec a=0$. Vận tốc được giữ nguyên cả độ lớn lẫn hướng; vật đang chuyển động sẽ chuyển động thẳng đều.', section=1)
    numeric('elevator_normal', '06',
            'Người khối lượng 60 kg đứng trong thang máy đang tăng tốc lên trên với gia tốc 2 m/s². Lấy g = 10 m/s². Áp lực người tác dụng lên sàn có độ lớn bao nhiêu?',
            720, 'N', r'Chọn chiều dương hướng lên: $N-mg=ma$. Do đó $N=m(g+a)=60(10+2)=720$ N. Áp lực lên sàn và lực sàn đỡ người có cùng độ lớn theo định luật III Newton.',
            alternatives=[600, 480, 120], m=60, a=2)
    value = 50 * math.cos(math.pi / 6) / 20
    numeric('oblique_pull', '06',
            'Kéo vali khối lượng 20 kg trên sàn ngang không ma sát bằng lực 50 N, chếch lên 30° so với phương ngang. Vali vẫn tiếp xúc sàn, lấy g = 10 m/s². Gia tốc của vali xấp xỉ bằng bao nhiêu?',
            value, 'm/s²', rf'Theo phương ngang, $ma=F\cos30^\circ$. Vậy $a=50\cos30^\circ/20\approx {fmt(value)}$ m/s². Theo phương đứng $N=mg-F\sin30^\circ=175$ N nên giả thiết tiếp xúc sàn phù hợp.',
            alternatives=[2.5, 1.25, 4.33], m=20, force=50, angle=30)
    value = 10 * (math.sin(math.pi / 6) - 0.2 * math.cos(math.pi / 6))
    numeric('incline_friction', '06',
            'Một vật đang trượt xuống mặt phẳng nghiêng góc 30° so với phương ngang, hệ số ma sát trượt 0,2. Lấy g = 10 m/s². Gia tốc theo chiều xuống dốc xấp xỉ bằng bao nhiêu?',
            value, 'm/s²', rf'Chiếu lực dọc dốc: $ma=mg\sin30^\circ-\mu mg\cos30^\circ$. Suy ra $a=10(0.5-0.2\cos30^\circ)\approx {fmt(value)}$ m/s². Ma sát hướng lên dốc vì vật đang trượt xuống.',
            alternatives=[5, 6.73, 1.73], angle=30, mu=0.2)
    numeric('string_tension', '06',
            'Vật khối lượng 4 kg treo bằng dây nhẹ. Một lực ngang 30 N giữ vật cân bằng, dây lệch so với phương thẳng đứng. Lấy g = 10 m/s². Lực căng dây bằng bao nhiêu?',
            50, 'N', r'Cân bằng cho $T_x=30$ N, $T_y=mg=40$ N. Vì hai thành phần vuông góc, $T=\sqrt{30^2+40^2}=50$ N. Không cộng trực tiếp 30 và 40.',
            alternatives=[70, 40, 30], m=4, force=30)
    numeric('atwood', '06',
            'Hai vật 3 kg và 5 kg nối bằng dây nhẹ không dãn vắt qua ròng rọc lý tưởng không khối lượng, không ma sát. Thả hệ từ nghỉ, lấy g = 10 m/s². Độ lớn gia tốc của mỗi vật bằng bao nhiêu?',
            2.5, 'm/s²', r'Xét cả hệ theo chiều chuyển động: $(m_2-m_1)g=(m_1+m_2)a$. Do đó $a=(5-3)10/(5+3)=2.5$ m/s². Vật nặng đi xuống, vật nhẹ đi lên.',
            alternatives=[10, 6.25, 4], m1=3, m2=5)
    numeric('linear_momentum', '07',
            'Vật có khối lượng 0,6 kg chuyển động với tốc độ 36 km/h. Độ lớn động lượng của vật là bao nhiêu?',
            6, 'kg·m/s', r'Đổi $36$ km/h $=10$ m/s. Động lượng có độ lớn $p=mv=0.6\cdot10=6$ kg·m/s. Động lượng là vectơ cùng hướng với vận tốc.',
            alternatives=[21.6, 3, 60], m=0.6, speed=36)
    numeric('wall_impulse', '07',
            'Quả bóng 0,4 kg bay vuông góc vào tường với tốc độ 5 m/s, bật ngược lại với tốc độ 3 m/s. Thời gian tương tác 0,1 s. Bỏ qua xung lượng các lực khác trong va chạm. Độ lớn lực trung bình của tường bằng bao nhiêu?',
            32, 'N', r'Chọn chiều bóng bay đến tường là dương: $v_i=5$, $v_f=-3$ m/s. $|\Delta p|=m|v_f-v_i|=0.4\cdot8=3.2$ N·s. Vì vậy $|\bar F|=|\Delta p|/\Delta t=32$ N.',
            alternatives=[8, 3.2, 20], m=0.4, vi=5, vf=-3, dt=0.1)
    numeric('inelastic_collision', '07',
            'Vật 2 kg chuyển động trên đường ngang với vận tốc +4 m/s va chạm với vật 3 kg đứng yên. Hai vật dính nhau sau va chạm. Bỏ qua xung lượng ngoại lực theo phương ngang. Vận tốc chung là bao nhiêu?',
            1.6, 'm/s', r'Bảo toàn động lượng: $m_1v_1+m_2v_2=(m_1+m_2)v$. Do đó $v=(2\cdot4+3\cdot0)/5=1.6$ m/s. Va chạm dính không bảo toàn động năng.',
            alternatives=[4, 2.67, -1.6], m1=2, m2=3, v1=4, v2=0)
    numeric('gun_recoil', '07',
            'Súng khối lượng 8 kg, chưa kể đạn, ban đầu đứng yên trên mặt ngang không ma sát. Bắn viên đạn 20 g theo chiều dương với vận tốc 400 m/s so với mặt đất. Bỏ qua khối lượng khí thuốc. Vận tốc giật lùi của súng bằng bao nhiêu?',
            -1, 'm/s', r'Động lượng ban đầu bằng không. $Mv+m v_d=0$, nên $v=-m v_d/M=-0.02\cdot400/8=-1$ m/s. Dấu âm biểu thị súng lùi ngược chiều viên đạn; vận tốc đạn đã cho so với mặt đất.',
            alternatives=[1, -0.5, -2], mass=8, bullet=0.02, speed=400)
    numeric('center_of_mass', '07',
            'Hai chất điểm khối lượng 2 kg và 3 kg nằm trên trục Ox, tại các tọa độ lần lượt 1 m và 6 m. Tọa độ khối tâm của hệ bằng bao nhiêu?',
            4, 'm', r'$x_C=(m_1x_1+m_2x_2)/(m_1+m_2)=(2\cdot1+3\cdot6)/5=4$ m. Khối tâm nằm gần chất điểm nặng hơn, không phải trung điểm hình học 3,5 m.',
            alternatives=[3.5, 5, 2], m1=2, m2=3, x1=1, x2=6)
    value = math.sqrt(40)
    numeric('rolling_cylinder', '03',
            'Hình trụ đặc đồng chất lăn không trượt từ nghỉ xuống một dốc có độ chênh cao 3 m. Cho I = mR²/2 quanh trục đối xứng, bỏ qua hao phí và lấy g = 10 m/s². Tốc độ khối tâm ở chân dốc xấp xỉ bằng bao nhiêu?',
            value, 'm/s', rf'Bảo toàn cơ năng với $v=\omega R$: $mgh=\frac12mv^2+\frac12I\omega^2=\frac34mv^2$. Suy ra $v=\sqrt{{4gh/3}}=\sqrt{{40}}\approx {fmt(value)}$ m/s. Cần tính cả động năng tịnh tiến và quay.',
            alternatives=[math.sqrt(60), math.sqrt(30), 10], h=3)
    numeric('angular_momentum_conservation', '03',
            'Một hệ quay quanh trục cố định có tổng mômen ngoại lực đối với trục bằng không. Mômen quán tính giảm từ 4 xuống 2 kg·m², tốc độ góc ban đầu 3 rad/s. Tốc độ góc sau bằng bao nhiêu?',
            6, 'rad/s', r'Bảo toàn mômen động lượng: $I_1\omega_1=I_2\omega_2$. Vậy $\omega_2=4\cdot3/2=6$ rad/s. Động năng quay không nhất thiết bảo toàn khi hệ thay đổi cấu hình.',
            alternatives=[1.5, 3, 12], i1=4, i2=2, omega=3)
    numeric('tangential_torque', '03',
            'Tác dụng lực tiếp tuyến 18 N vào vành đĩa bán kính 0,4 m. Lực nằm trong mặt phẳng đĩa. Độ lớn mômen lực đối với trục qua tâm vuông góc mặt đĩa bằng bao nhiêu?',
            7.2, 'N·m', r'Lực tiếp tuyến vuông góc với bán kính nên $\tau=RF\sin90^\circ=0.4\cdot18=7.2$ N·m. Dùng bán kính, không dùng đường kính.',
            alternatives=[14.4, 45, 3.6], radius=0.4, force=18)
    value = 0.6 * (300 * 2 * math.pi / 60) / 10
    numeric('braking_torque', '03',
            'Bánh đà có mômen quán tính 0,6 kg·m² quay với tốc độ 300 vòng/phút, sau đó bị hãm chậm dần đều và dừng trong 10 s. Độ lớn mômen lực hãm xấp xỉ bằng bao nhiêu?',
            value, 'N·m', rf'Đổi $\omega_0=300\cdot2\pi/60=10\pi$ rad/s. $|\alpha|=\omega_0/10=\pi$ rad/s², nên $|\tau|=I|\alpha|=0.6\pi\approx {fmt(value)}$ N·m. Mômen hãm có chiều ngược với vận tốc góc.',
            alternatives=[18, 0.6, 3.77], inertia=0.6, rpm=300, dt=10)
    numeric('compression_heat', '05',
            'Nén khí đẳng áp ở 200 kPa từ 30 lít xuống 10 lít. Trong quá trình này nội năng giảm 3000 J. Dùng Q = ΔU + A, với A là công khí thực hiện. Nhiệt lượng khí nhận vào theo dấu đại số bằng bao nhiêu?',
            -7000, 'J', r'$A=p(V_2-V_1)=200000(0.010-0.030)=-4000$ J. $Q=\Delta U+A=-3000-4000=-7000$ J. Dấu âm nghĩa là khí tỏa 7000 J ra môi trường.',
            alternatives=[7000, -1000, 1000], pressure=200000, vi=0.03, vf=0.01, du=-3000)
    value = 2 * 1.5 * R * 150
    numeric('isochoric_heat', '05',
            'Nung nóng đẳng tích 2 mol khí lý tưởng đơn nguyên tử từ 300 K lên 450 K. Lấy R = 8,315 J/(mol·K), Cv = 3R/2. Nhiệt lượng khí nhận là bao nhiêu?',
            value, 'J', rf'Đẳng tích nên $A=0$, $Q=\Delta U=nC_V\Delta T=2\cdot\frac32\cdot8.315\cdot150={fmt(value)}$ J. Không dùng $C_p=5R/2$ cho quá trình này.',
            alternatives=[2 * 2.5 * R * 150, 2 * R * 150, value / 2], n=2, ti=300, tf=450)
    numeric('calorimetry', '05',
            'Cần cung cấp nhiệt lượng bao nhiêu để làm 0,5 kg nước tăng nhiệt độ từ 20 °C lên 50 °C? Cho nhiệt dung riêng không đổi c = 4200 J/(kg·K), không có chuyển thể hoặc thất thoát nhiệt.',
            63, 'kJ', r'$Q=mc\Delta T=0.5\cdot4200\cdot(50-20)=63000$ J $=63$ kJ. Độ tăng nhiệt độ 30 °C cũng bằng 30 K; không cộng 273,15 vào độ chênh lệch.',
            alternatives=[105, 42, 31.5], m=0.5, c=4200, ti=20, tf=50)
    value = R * 300 * math.log(2)
    numeric('isothermal_work', '05',
            'Một mol khí lý tưởng giãn nở đẳng nhiệt thuận nghịch ở 300 K từ thể tích V lên 2V. Lấy R = 8,315 J/(mol·K). Công khí thực hiện xấp xỉ bằng bao nhiêu?',
            value, 'J', rf'$A=\int p\,dV=nRT\ln(V_2/V_1)=1\cdot8.315\cdot300\ln2\approx {fmt(value)}$ J. Đẳng nhiệt của khí lý tưởng có $\Delta U=0$, vì vậy khí nhận lượng nhiệt $Q=A$.',
            alternatives=[-value, R * 300, value * 2], n=1, temp=300, ratio=2)
    value = 16 * (1 / 2) ** (1 / 1.4)
    numeric('adiabatic_volume', '04',
            'Khí O₂ lý tưởng được nén đoạn nhiệt thuận nghịch từ 1 atm, 16 lít đến áp suất 2 atm. Bỏ qua kích thích dao động, cho γ = 1,4. Thể tích cuối xấp xỉ bằng bao nhiêu?',
            value, 'lít', rf'$p_1V_1^\gamma=p_2V_2^\gamma$, nên $V_2=V_1(p_1/p_2)^{{1/\gamma}}=16(1/2)^{{1/1.4}}\approx {fmt(value)}$ lít. Không dùng định luật Boyle của quá trình đẳng nhiệt.',
            alternatives=[8, 32, 16], vi=16, pi=1, pf=2, gamma=1.4)
    value = 0.4 * R * 300 / 100000 * 1000
    numeric('ideal_gas_volume', '04',
            'Bình chứa 0,4 mol khí lý tưởng ở 300 K và 100 kPa. Lấy R = 8,315 J/(mol·K). Thể tích khí bằng bao nhiêu lít?',
            value, 'lít', rf'$V=nRT/p=0.4\cdot8.315\cdot300/100000={value / 1000:.6f}$ m³, nên $V\approx {fmt(value)}$ lít. Nhân 1000 khi đổi m³ sang lít.',
            alternatives=[value / 2, value * 2, value * 10], n=0.4, temp=300, pressure=100000)
    numeric('combined_gas_law', '04',
            'Một lượng khí lý tưởng cố định chuyển từ trạng thái 300 K, 100 kPa, 10 lít sang trạng thái 150 kPa, 12 lít. Nhiệt độ cuối bằng bao nhiêu?',
            540, 'K', r'$p_1V_1/T_1=p_2V_2/T_2$. Do đó $T_2=T_1p_2V_2/(p_1V_1)=300\cdot150\cdot12/(100\cdot10)=540$ K. Các áp suất và thể tích đã cùng đơn vị tương ứng.',
            alternatives=[360, 450, 250], ti=300, pi=100, vi=10, pf=150, vf=12)
    numeric('variable_force_work', '02',
            'Vật dịch chuyển theo chiều dương trục Ox từ x = 0 đến x = 2 m dưới lực Fx = 3x², với Fx tính bằng N và x bằng m. Công lực này bằng bao nhiêu?',
            8, 'J', r'Lực thay đổi theo vị trí nên $A=\int_0^2 3x^2\,dx=[x^3]_0^2=8$ J. Không lấy lực ở điểm cuối nhân toàn bộ độ dời.',
            alternatives=[24, 12, 4], coefficient=3, xi=0, xf=2)
    numeric('rebound_height', '02',
            'Thả bóng từ độ cao 5 m xuống sàn. Sau mỗi lần va chạm, cơ năng của bóng ngay sau va chạm bằng 80% cơ năng ngay trước va chạm. Bỏ qua cản không khí. Độ cao cực đại sau lần nảy thứ hai bằng bao nhiêu?',
            3.2, 'm', r'Ở các đỉnh quỹ đạo $E=mgh$, nên mỗi lần nảy độ cao nhân với 0,8. Sau hai lần: $h_2=5\cdot0.8^2=3.2$ m. Không lấy 80% của tốc độ vì dữ kiện là tỉ lệ năng lượng.',
            alternatives=[4, 3, 2.56], h=5, retained=0.8, count=2)
    numeric('average_acceleration', '01',
            'Chất điểm chuyển động dọc Ox với vận tốc v = 2t² − 1 (m/s), t tính bằng giây. Gia tốc trung bình từ t = 0 đến t = 3 s bằng bao nhiêu?',
            6, 'm/s²', r'$\bar a=(v(3)-v(0))/(3-0)=(17-(-1))/3=6$ m/s². Gia tốc tức thời $a=4t$ tại cuối khoảng là 12 m/s², khác gia tốc trung bình.',
            alternatives=[12, 17, 18], coefficient=2, t1=0, t2=3)
    assert len(rows) == 25
    return rows


def create_exercises(variant):
    """Fourteen practice papers containing calculation exercises only."""
    rows, add, numeric = question_builders(variant + 5)
    x0, b, t = [
        (7, 0.6, 5),
        (3, 1.4, 4),
        (9, 0.5, 6),
        (8, 2, 3),
        (11, 0.4, 5),
        (12, 0.7, 4),
        (13, 0.9, 3),
        (14, 1.1, 5),
        (15, 1.3, 4),
        (16, 1.6, 3),
        (17, 1.8, 5),
        (18, 2.2, 4),
        (19, 2.4, 3),
        (20, 2.6, 5),
    ][variant]
    value = -b * t ** 2
    numeric('average_velocity', '01',
            rf'Một hạt chuyển động theo $x={x0}-{fmt(b)}t^3$ (m, s). Tính vận tốc trung bình trong khoảng từ 0 đến ${t}$ s.',
            value, 'm/s', rf'$x(0)={x0}$ m, $x({t})={fmt(x0 - b * t ** 3)}$ m. Vậy $\bar v=[x({t})-x(0)]/{t}={fmt(value)}$ m/s. Dấu âm thể hiện độ dời ngược chiều dương.',
            alternatives=[-value, 3 * value, value / 2], x0=x0, b=b, t=t)
    ax, by, cy = [
        (2, 8, 16),
        (4, 12, 128),
        (3, 15, 108),
        (5, 10, 125),
        (2, 10, 24),
        (3, 18, 54),
        (4, 8, 192),
        (5, 15, 250),
        (6, 24, 864),
        (7, 35, 686),
        (8, 48, 512),
        (9, 18, 2187),
        (10, 30, 4000),
        (11, 44, 1331),
    ][variant]
    linear, cubic = by / ax, cy / ax ** 3
    answer = rf'$y={fmt(linear)}x-{fmt(cubic)}x^3$'
    add('trajectory', '01',
        rf'Tọa độ của hạt là $x={ax}t$, $y={by}t-{cy}t^3$ (cm, s). Loại tham số thời gian để tìm phương trình quỹ đạo, với x và y tính bằng cm.',
        answer, [rf'$y={by}x-{cy}x^3$', rf'$y={fmt(linear)}x+{fmt(cubic)}x^3$', rf'$y={fmt(linear)}x^2-{fmt(cubic)}x^3$'],
        rf'Từ $t=x/{ax}$, thay vào tọa độ y: $y={by}(x/{ax})-{cy}(x/{ax})^3$. Rút gọn được {answer}. Hệ số của $x^3$ là ${cy}/{ax}^3={fmt(cubic)}$.', ax=ax, by=by, cy=cy)
    coefficient, t1, t2 = [
        (3, 1, 4),
        (4, 0, 2),
        (1.5, 2, 6),
        (2.5, 1, 3),
        (0.5, 1, 5),
        (1.2, 2, 4),
        (1.8, 0, 5),
        (2.2, 1, 4),
        (2.8, 2, 5),
        (3.2, 0, 3),
        (3.5, 1, 5),
        (4.5, 2, 4),
        (5, 1, 3),
        (6, 0, 4),
    ][variant]
    value = coefficient * (t1 + t2)
    numeric('average_acceleration', '01',
            rf'Vận tốc một vật dọc Ox là $v={fmt(coefficient)}t^2-1$ (m/s), t tính bằng giây. Gia tốc trung bình từ ${t1}$ s đến ${t2}$ s bằng bao nhiêu?',
            value, 'm/s²', rf'$\bar a=[v(t_2)-v(t_1)]/(t_2-t_1)={fmt(coefficient)}({t2}^2-{t1}^2)/({t2}-{t1})={fmt(value)}$ m/s². Hằng số trong vận tốc triệt tiêu khi lấy hiệu.',
            alternatives=[value / 2, value * 2, -value], coefficient=coefficient, t1=t1, t2=t2)

    m, k, v = [
        (0.1, 40, 0.8),
        (0.36, 144, 1),
        (0.25, 25, 0.6),
        (0.49, 196, 1.6),
        (0.04, 36, 1.5),
        (0.09, 81, 1.8),
        (0.16, 144, 2.1),
        (0.25, 225, 2.4),
        (0.36, 324, 2.7),
        (0.49, 441, 3),
        (0.64, 576, 3.3),
        (0.81, 729, 3.6),
        (1, 900, 3.9),
        (1.21, 1089, 4.2),
    ][variant]
    value = v * math.sqrt(m / k) * 100
    numeric('spring_amplitude', '02',
            rf'Vật ${fmt(m * 1000)}$ g gắn với lò xo ${k}$ N/m trên mặt ngang không ma sát. Khi qua vị trí lò xo không biến dạng, vật có tốc độ ${fmt(v)}$ m/s. Tính độ dãn cực đại của lò xo.',
            value, 'cm', rf'Bảo toàn cơ năng: $mv_0^2/2=kA^2/2$. Suy ra $A={fmt(v)}\sqrt{{{fmt(m)}/{k}}}={fmt(value / 100)}$ m $={fmt(value)}$ cm. Đây là khoảng cách cực đại đến vị trí cân bằng.',
            alternatives=[value / 2, value * 2, value * 1.5], m=m, k=k, v=v)
    k, xi, xf = [
        (600, 0.12, 0.08),
        (300, 0.14, 0.06),
        (1200, 0.06, 0.02),
        (250, 0.16, 0.08),
        (700, 0.1, 0.04),
        (900, 0.12, 0.06),
        (1100, 0.08, 0.02),
        (450, 0.14, 0.08),
        (650, 0.16, 0.1),
        (750, 0.18, 0.12),
        (850, 0.2, 0.14),
        (950, 0.15, 0.05),
        (1250, 0.12, 0.04),
        (1500, 0.1, 0.06),
    ][variant]
    value = k * (xi ** 2 - xf ** 2) / 2
    numeric('spring_work', '02',
            rf'Lò xo có k = ${k}$ N/m đang dãn ${fmt(xi * 100)}$ cm, sau đó co về độ dãn ${fmt(xf * 100)}$ cm. Tính công của lực đàn hồi trong sự dịch chuyển này.',
            value, 'J', rf'$A=U_i-U_f=\frac12\cdot{k}({fmt(xi)}^2-{fmt(xf)}^2)={fmt(value)}$ J. Độ dãn được đổi sang mét trước khi bình phương; thế năng giảm nên công dương.',
            alternatives=[-value, value / 2, 2 * value], k=k, xi=xi, xf=xf)
    coefficient, xi, xf = [
        (6, 1, 3),
        (3, 1, 4),
        (9, 0, 3),
        (12, 1, 2),
        (15, 0, 2),
        (18, 1, 3),
        (21, 0, 3),
        (24, 1, 2),
        (27, 2, 4),
        (30, 1, 4),
        (33, 0, 2),
        (36, 2, 3),
        (39, 1, 3),
        (42, 0, 4),
    ][variant]
    value = coefficient * (xf ** 3 - xi ** 3) / 3
    numeric('variable_force_work', '02',
            rf'Lực tác dụng dọc Ox có biểu thức $F_x={coefficient}x^2$ (N), x đo bằng m. Tính công khi điểm đặt lực dịch chuyển từ x = ${xi}$ m đến x = ${xf}$ m.',
            value, 'J', rf'$A=\int_{{{xi}}}^{{{xf}}}{coefficient}x^2\,dx=\frac{{{coefficient}}}{{3}}({xf}^3-{xi}^3)={fmt(value)}$ J. Công là tích phân theo vị trí vì lực không cố định.',
            alternatives=[value / 2, value * 3, -value], coefficient=coefficient, xi=xi, xf=xf)
    m, h = [
        (0.15, 12),
        (0.8, 4),
        (0.35, 6),
        (1.2, 2.5),
        (0.12, 15),
        (0.18, 10),
        (0.22, 8),
        (0.28, 7),
        (0.32, 6),
        (0.45, 4),
        (0.55, 3),
        (0.65, 2),
        (0.75, 5),
        (0.9, 2.5),
    ][variant]
    value = m * 10 * h
    numeric('free_fall_energy', '02',
            rf'Một vật ${fmt(m)}$ kg được thả từ nghỉ ở độ cao ${fmt(h)}$ m. Chọn mốc thế năng tại đất, bỏ qua sức cản, g = 10 m/s². Tính cơ năng khi vật đi qua độ cao bằng nửa độ cao thả.',
            value, 'J', rf'Ban đầu động năng bằng 0, nên $E=mgh={fmt(m)}\cdot10\cdot{fmt(h)}={fmt(value)}$ J. Trong quá trình rơi, cơ năng bảo toàn. Khi qua h/2, tổng động năng và thế năng vẫn bằng giá trị này.',
            alternatives=[value / 2, 2 * value, value / 4], m=m, h=h)

    inertia, omega = [
        (0.8, 30),
        (2.5, 16),
        (1.2, 25),
        (0.4, 40),
        (0.6, 18),
        (1.8, 14),
        (0.9, 24),
        (2.2, 10),
        (3.2, 12),
        (0.75, 32),
        (1.6, 22),
        (2.8, 15),
        (0.45, 36),
        (3.5, 8),
    ][variant]
    value = inertia * omega ** 2 / 2
    numeric('rotational_energy', '03',
            rf'Bánh đà có mômen quán tính ${fmt(inertia)}$ kg·m² quay quanh trục cố định với tốc độ góc ${omega}$ rad/s. Tính động năng quay của bánh đà.',
            value, 'J', rf'$K_q=I\omega^2/2={fmt(inertia)}\cdot{omega}^2/2={fmt(value)}$ J. Phải bình phương tốc độ góc và có hệ số 1/2.',
            alternatives=[2 * value, value / 2, inertia * omega], inertia=inertia, omega=omega)
    mass, radius, alpha = [
        (6, 0.4, 5),
        (2, 0.3, 12),
        (8, 0.25, 6),
        (10, 0.2, 9),
        (3, 0.2, 7),
        (4, 0.3, 9),
        (5, 0.4, 11),
        (2, 0.5, 13),
        (3, 0.6, 3),
        (8, 0.1, 15),
        (6, 0.2, 8),
        (8, 0.3, 5),
        (10, 0.4, 4),
        (4, 0.5, 6),
    ][variant]
    value = mass * radius ** 2 * alpha / 2
    numeric('torque', '03',
            rf'Đĩa đặc đồng chất khối lượng ${mass}$ kg, bán kính ${fmt(radius)}$ m có gia tốc góc ${alpha}$ rad/s² quanh trục đối xứng cố định. Cho $I=MR^2/2$. Tính độ lớn mômen hợp lực.',
            value, 'N·m', rf'$I={mass}\cdot{fmt(radius)}^2/2={fmt(mass * radius ** 2 / 2)}$ kg·m². Mômen hợp lực $\tau=I\alpha={fmt(value)}$ N·m. Chỉ dùng mômen quán tính đối với đúng trục đã cho.',
            alternatives=[value / 2, 2 * value, 4 * value], mass=mass, radius=radius, alpha=alpha)
    a, b, theta0 = [
        (10, 4, 6),
        (12, 7, 4),
        (14, 3, 9),
        (16, 6, 5),
        (18, 5, 8),
        (20, 8, 3),
        (22, 9, 7),
        (24, 4, 10),
        (26, 6, 12),
        (28, 11, 2),
        (30, 7, 11),
        (32, 13, 4),
        (34, 10, 15),
        (36, 12, 9),
    ][variant]
    answer = rf'$\theta={a // 2}t^2-{b}t+{theta0}$ rad'
    add('angular_position', '03',
        rf'Con quay có $\omega_z={a}t-{b}$ (rad/s), với t tính bằng giây. Biết $\theta(0)={theta0}$ rad. Tìm tọa độ góc theo thời gian.',
        answer, [rf'$\theta={a}t^2-{b}t+{theta0}$ rad', rf'$\theta={a // 2}t^2+{b}t+{theta0}$ rad', rf'$\theta={a // 2}t^2-{b}t-{theta0}$ rad'],
        rf'$\theta(t)=\theta(0)+\int_0^t({a}u-{b})\,du={theta0}+{a // 2}t^2-{b}t$. Vì vậy {answer}. Đạo hàm lại cho đúng vận tốc góc và giá trị tại t = 0 khớp điều kiện đầu.', a=a, b=b, theta0=theta0)
    inertia, rpm, dt = [
        (0.5, 240, 8),
        (0.8, 180, 12),
        (1.2, 120, 6),
        (0.3, 600, 15),
        (1, 360, 5),
        (0.4, 450, 9),
        (0.9, 480, 10),
        (1.5, 240, 12),
        (0.7, 300, 15),
        (2, 180, 6),
        (0.25, 720, 8),
        (0.8, 600, 20),
        (1.6, 150, 16),
        (1.1, 540, 18),
    ][variant]
    value = inertia * rpm * 2 * math.pi / 60 / dt
    numeric('braking_torque', '03',
            rf'Bánh đà có I = ${fmt(inertia)}$ kg·m² đang quay ${rpm}$ vòng/phút. Mômen cản không đổi làm bánh đà dừng sau ${dt}$ s. Tính độ lớn mômen cản.',
            value, 'N·m', rf'Đổi $\omega_0={rpm}\cdot2\pi/60$ rad/s. Vì hãm đều, $|\alpha|=\omega_0/{dt}$. Vậy $|\tau|={fmt(inertia)}\cdot({rpm}\cdot2\pi/60)/{dt}\approx {fmt(value)}$ N·m.',
            alternatives=[2 * value, value / 2, 4 * value], inertia=inertia, rpm=rpm, dt=dt)

    temp, vi, vf = [
        (400, 10, 20),
        (350, 12, 18),
        (450, 8, 24),
        (330, 15, 25),
        (310, 10, 15),
        (340, 8, 20),
        (370, 12, 30),
        (380, 15, 20),
        (410, 9, 18),
        (420, 14, 28),
        (440, 16, 24),
        (460, 20, 30),
        (480, 18, 36),
        (500, 25, 40),
    ][variant]
    value = temp * (vi / vf) ** 0.4
    numeric('adiabatic_temperature', '04',
            rf'Khí lưỡng nguyên tử giãn nở đoạn nhiệt thuận nghịch từ ${temp}$ K, ${vi}$ lít tới thể tích ${vf}$ lít. Cho γ = 1,4, bỏ qua kích thích dao động phân tử. Tính nhiệt độ cuối.',
            value, 'K', rf'$T_1V_1^{{\gamma-1}}=T_2V_2^{{\gamma-1}}$. Vì vậy $T_2={temp}({vi}/{vf})^{{0.4}}\approx {fmt(value)}$ K. Khí thực hiện công mà không nhận nhiệt nên nhiệt độ giảm.',
            alternatives=[temp, temp * vi / vf, temp * vf / vi], temp=temp, vi=vi, vf=vf)
    p1, v1, v2 = [
        (180000, 750, 250),
        (300000, 900, 300),
        (160000, 500, 200),
        (220000, 600, 150),
        (140000, 800, 200),
        (170000, 600, 300),
        (190000, 900, 150),
        (210000, 700, 350),
        (230000, 1000, 250),
        (260000, 1200, 400),
        (280000, 450, 150),
        (320000, 750, 300),
        (350000, 600, 100),
        (400000, 1400, 350),
    ][variant]
    value = p1 * v1 / v2 / 1000
    numeric('isothermal_pressure', '04',
            rf'Giữ nhiệt độ một lượng khí lý tưởng không đổi, nén từ ${v1}$ cm³ xuống ${v2}$ cm³. Áp suất ban đầu ${fmt(p1 / 1000)}$ kPa. Tính áp suất sau khi nén.',
            value, 'kPa', rf'Áp dụng $p_1V_1=p_2V_2$: $p_2={fmt(p1 / 1000)}\cdot{v1}/{v2}={fmt(value)}$ kPa. Thể tích giảm nên áp suất tăng; hai thể tích cùng đơn vị nên lấy tỉ số trực tiếp.',
            alternatives=[p1 / 1000, p1 * v2 / v1 / 1000, 2 * value], p1=p1, v1=v1, v2=v2)
    ti, pi, vi, pf, vf = [
        (320, 120, 8, 180, 10),
        (280, 100, 15, 200, 9),
        (360, 150, 12, 100, 18),
        (300, 80, 20, 160, 15),
        (310, 100, 12, 150, 16),
        (330, 110, 10, 220, 8),
        (350, 140, 15, 210, 12),
        (370, 160, 8, 200, 16),
        (390, 180, 20, 120, 30),
        (410, 200, 18, 250, 12),
        (430, 150, 14, 300, 10),
        (450, 120, 25, 180, 20),
        (470, 240, 10, 160, 18),
        (490, 210, 16, 280, 12),
    ][variant]
    value = ti * pf * vf / (pi * vi)
    numeric('combined_gas_law', '04',
            rf'Khí lý tưởng có lượng chất không đổi. Trạng thái đầu: T = ${ti}$ K, p = ${pi}$ kPa, V = ${vi}$ lít. Trạng thái sau: p = ${pf}$ kPa, V = ${vf}$ lít. Tìm nhiệt độ sau.',
            value, 'K', rf'$T_2=T_1p_2V_2/(p_1V_1)={ti}\cdot{pf}\cdot{vf}/({pi}\cdot{vi})={fmt(value)}$ K. Phương trình áp dụng cho nhiệt độ tuyệt đối và lượng khí không đổi.',
            alternatives=[value / 2, value * 2, value * 1.5], ti=ti, pi=pi, vi=vi, pf=pf, vf=vf)

    hot, cold = [
        (900, 360),
        (1200, 420),
        (600, 240),
        (800, 200),
        (1050, 315),
        (1100, 275),
        (1300, 520),
        (1400, 490),
        (1600, 720),
        (1500, 300),
        (1800, 270),
        (1200, 660),
        (1700, 1020),
        (2000, 1300),
    ][variant]
    value = 100 * (1 - cold / hot)
    numeric('carnot', '05',
            rf'Máy nhiệt Carnot có nguồn nóng ${hot}$ K, nguồn lạnh ${cold}$ K. Tính hiệu suất tối đa của máy, biểu diễn theo phần trăm.',
            value, '%', rf'$\eta=1-T_l/T_n=1-{cold}/{hot}={fmt(value / 100)}$, tức ${fmt(value)}\%$. Hai nhiệt độ được cho bằng Kelvin nên dùng trực tiếp trong tỉ số.',
            alternatives=[100 - value, value / 2, 100 * cold / (hot + cold)], hot=hot, cold=cold)
    pressure, vi, vf, du = [
        (150000, 0.04, 0.02, -2000),
        (300000, 0.025, 0.015, -1500),
        (250000, 0.03, 0.01, -1000),
        (120000, 0.05, 0.02, -2400),
        (180000, 0.05, 0.03, -1200),
        (220000, 0.04, 0.025, -1800),
        (280000, 0.03, 0.02, -2200),
        (160000, 0.06, 0.035, -1600),
        (240000, 0.045, 0.025, -1400),
        (320000, 0.025, 0.01, -2000),
        (140000, 0.07, 0.04, -2800),
        (260000, 0.05, 0.03, -1800),
        (200000, 0.08, 0.045, -3000),
        (300000, 0.035, 0.015, -2500),
    ][variant]
    value = du + pressure * (vf - vi)
    numeric('compression_heat', '05',
            rf'Một lượng khí bị nén đẳng áp ${fmt(pressure / 1000)}$ kPa từ ${fmt(vi * 1000)}$ lít xuống ${fmt(vf * 1000)}$ lít. Nội năng thay đổi ΔU = ${du}$ J. Theo Q = ΔU + A, A là công khí thực hiện, tính Q.',
            value, 'J', rf'$A=p(V_f-V_i)={fmt(pressure / 1000)}({fmt(vf * 1000)}-{fmt(vi * 1000)})={fmt(pressure * (vf - vi))}$ J, vì $1$ kPa·lít $=1$ J. Suy ra $Q=\Delta U+A={fmt(value)}$ J. Giá trị âm nghĩa là khí tỏa nhiệt.',
            alternatives=[-value, value / 2, value * 2], pressure=pressure, vi=vi, vf=vf, du=du)
    n, ti, tf = [
        (1, 280, 400),
        (1.5, 300, 380),
        (3, 320, 420),
        (2.4, 250, 350),
        (1, 260, 320),
        (2, 290, 370),
        (3, 310, 430),
        (4, 330, 470),
        (5, 350, 510),
        (6, 280, 460),
        (7, 300, 500),
        (8, 320, 420),
        (9, 340, 580),
        (10, 360, 580),
    ][variant]
    value = n * 1.5 * R * (tf - ti)
    numeric('isochoric_heat', '05',
            rf'Bình cứng chứa ${fmt(n)}$ mol khí lý tưởng đơn nguyên tử. Nhiệt độ tăng từ ${ti}$ K lên ${tf}$ K. Cho R = 8,315 J/(mol·K), Cv = 3R/2. Tính nhiệt lượng khí nhận.',
            value, 'J', rf'Bình cứng cho $\Delta V=0$, do đó $A=0$ và $Q=nC_V(T_f-T_i)={fmt(n)}\cdot1.5\cdot8.315\cdot({tf}-{ti})={fmt(value)}$ J. Toàn bộ nhiệt nhận làm tăng nội năng.',
            alternatives=[value / 1.5, value * 5 / 3, 2 * value], n=n, ti=ti, tf=tf)
    m, c, ti, tf = [
        (0.8, 4200, 25, 75),
        (1.2, 4200, 15, 45),
        (0.6, 4200, 30, 80),
        (2, 4200, 20, 60),
        (0.4, 4200, 15, 55),
        (0.7, 4200, 20, 50),
        (0.9, 4200, 25, 65),
        (1.1, 4200, 30, 65),
        (1.3, 4200, 10, 50),
        (1.4, 4200, 15, 60),
        (1.6, 4200, 20, 70),
        (1.8, 4200, 25, 80),
        (2.2, 4200, 30, 90),
        (2.5, 4200, 40, 75),
    ][variant]
    value = m * c * (tf - ti) / 1000
    numeric('calorimetry', '05',
            rf'Đun ${fmt(m)}$ kg nước từ ${ti}$ °C lên ${tf}$ °C. Cho c = ${c}$ J/(kg·K), bỏ qua nhiệt dung bình và hao phí, không có chuyển thể. Tính nhiệt lượng cần cung cấp theo kJ.',
            value, 'kJ', rf'$Q=mc\Delta T={fmt(m)}\cdot{c}\cdot({tf}-{ti})={fmt(value * 1000)}$ J $={fmt(value)}$ kJ. Độ chênh nhiệt độ theo °C và K có cùng trị số.',
            alternatives=[value / 2, 2 * value, value * 1000], m=m, c=c, ti=ti, tf=tf)

    m, a = [
        (50, 1.5),
        (70, 2),
        (45, 3),
        (80, 1),
        (55, 1),
        (65, 1.5),
        (75, 2.5),
        (85, 0.5),
        (90, 3),
        (40, 4),
        (48, 2),
        (52, 3.5),
        (68, 1),
        (72, 1.5),
    ][variant]
    value = m * (10 + a)
    numeric('elevator_normal', '06',
            rf'Một người khối lượng ${m}$ kg đứng yên tương đối với thang máy đang có gia tốc hướng lên ${fmt(a)}$ m/s². Lấy g = 10 m/s². Tính độ lớn phản lực sàn tác dụng lên người.',
            value, 'N', rf'Chiếu định luật II Newton theo chiều lên: $N-mg=ma$. Vậy $N={m}(10+{fmt(a)})={fmt(value)}$ N. Phản lực lớn hơn trọng lượng vì gia tốc hướng lên.',
            alternatives=[m * 10, m * (10 - a), m * a], m=m, a=a)
    angle, mu = [
        (30, 0.1),
        (45, 0.2),
        (60, 0.3),
        (30, 0.4),
        (30, 0.15),
        (45, 0.1),
        (60, 0.2),
        (35, 0.25),
        (40, 0.3),
        (50, 0.35),
        (25, 0.1),
        (55, 0.2),
        (65, 0.3),
        (70, 0.4),
    ][variant]
    radians = math.radians(angle)
    value = 10 * (math.sin(radians) - mu * math.cos(radians))
    numeric('incline_friction', '06',
            rf'Vật trượt xuống dốc nghiêng ${angle}$° so với mặt ngang, hệ số ma sát trượt ${fmt(mu)}$. Lấy g = 10 m/s². Tính gia tốc dọc dốc, chiều dương xuống dốc.',
            value, 'm/s²', rf'Phản lực $N=mg\cos{angle}^\circ$. Chiếu lực dọc dốc: $a=g(\sin{angle}^\circ-\mu\cos{angle}^\circ)\approx {fmt(value)}$ m/s². Trọng lực kéo xuống dốc, ma sát cản lên dốc.',
            alternatives=[10 * math.sin(radians), 10 * (math.sin(radians) + mu * math.cos(radians)), value / 2], angle=angle, mu=mu)
    m1, m2 = [
        (2, 6),
        (4, 6),
        (1.5, 4.5),
        (5, 7),
        (2, 3),
        (3, 4),
        (4, 5),
        (6, 9),
        (7, 11),
        (8, 12),
        (2.5, 3.5),
        (3.5, 6.5),
        (4.5, 7.5),
        (6, 14),
    ][variant]
    value = 10 * (m2 - m1) / (m1 + m2)
    numeric('atwood', '06',
            rf'Hệ Atwood có hai vật ${fmt(m1)}$ kg và ${fmt(m2)}$ kg treo hai đầu dây nhẹ, không dãn qua ròng rọc không khối lượng, không ma sát. Lấy g = 10 m/s². Tính độ lớn gia tốc sau khi thả.',
            value, 'm/s²', rf'Với $m_2>m_1$: $m_2g-T=m_2a$, $T-m_1g=m_1a$. Cộng lại: $a=10({fmt(m2)}-{fmt(m1)})/({fmt(m1)}+{fmt(m2)})={fmt(value)}$ m/s².',
            alternatives=[value / 2, value * 1.5, 10], m1=m1, m2=m2)
    m, force = [
        (3, 40),
        (5, 120),
        (8, 60),
        (12, 50),
        (6, 80),
        (8, 150),
        (9, 120),
        (15, 80),
        (7, 240),
        (16, 120),
        (20, 150),
        (24, 70),
        (28, 210),
        (30, 160),
    ][variant]
    value = math.hypot(m * 10, force)
    numeric('string_tension', '06',
            rf'Vật ${m}$ kg treo trên dây nhẹ và chịu thêm lực ngang không đổi ${force}$ N. Vật ở trạng thái cân bằng, lấy g = 10 m/s². Tính lực căng dây.',
            value, 'N', rf'Thành phần lực căng theo phương đứng cân bằng trọng lực ${m * 10}$ N; thành phần ngang cân bằng lực ${force}$ N. Do đó $T=\sqrt{{{m * 10}^2+{force}^2}}={fmt(value)}$ N.',
            alternatives=[m * 10 + force, value / 2, 2 * value], m=m, force=force)

    m, vi, vf, dt = [
        (0.2, 8, -4, 0.05),
        (0.5, 6, -2, 0.2),
        (0.3, 10, -5, 0.1),
        (0.6, 4, -3, 0.15),
        (0.25, 12, -4, 0.1),
        (0.35, 9, -3, 0.15),
        (0.45, 7, -5, 0.12),
        (0.55, 8, -6, 0.2),
        (0.65, 5, -2, 0.07),
        (0.75, 6, -4, 0.25),
        (0.85, 10, -2, 0.16),
        (0.95, 11, -5, 0.08),
        (1.1, 9, -6, 0.3),
        (1.3, 8, -5, 0.26),
    ][variant]
    value = m * abs(vf - vi) / dt
    numeric('wall_impulse', '07',
            rf'Bóng ${fmt(m)}$ kg va vuông góc vào tường với tốc độ ${vi}$ m/s và bật ngược với tốc độ ${abs(vf)}$ m/s. Tiếp xúc kéo dài ${fmt(dt)}$ s; bỏ qua xung lượng lực khác. Tính độ lớn lực trung bình của tường.',
            value, 'N', rf'Chọn chiều ban đầu dương: $v_i={vi}$, $v_f={vf}$ m/s. $|\bar F|=m|v_f-v_i|/\Delta t={fmt(m)}|{vf}-{vi}|/{fmt(dt)}={fmt(value)}$ N. Phải cộng hai tốc độ khi bóng bật ngược.',
            alternatives=[m * abs(abs(vf) - vi) / dt, value * 0.75, 2 * value], m=m, vi=vi, vf=vf, dt=dt)
    m1, m2, v1, v2 = [
        (1, 2, 6, 0),
        (3, 2, 5, 0),
        (4, 1, 3, 0),
        (2, 4, 9, 0),
        (2, 5, 7, 0),
        (3, 4, 8, 0),
        (5, 2, 4, 0),
        (6, 3, 5, 0),
        (4, 5, 6, 0),
        (7, 2, 3, 0),
        (3, 6, 10, 0),
        (5, 5, 9, 0),
        (8, 4, 7, 0),
        (9, 3, 8, 0),
    ][variant]
    value = (m1 * v1 + m2 * v2) / (m1 + m2)
    numeric('inelastic_collision', '07',
            rf'Xe ${m1}$ kg đang chạy theo chiều dương với ${v1}$ m/s đâm vào xe ${m2}$ kg đứng yên và dính vào nhau. Bỏ qua xung lượng ngoại lực theo phương chuyển động. Tính vận tốc hai xe sau va chạm.',
            value, 'm/s', rf'Bảo toàn động lượng: $({m1}+{m2})v={m1}\cdot{v1}+{m2}\cdot0$. Suy ra $v={fmt(value)}$ m/s, cùng chiều xe ban đầu. Va chạm dính bảo toàn động lượng nhưng không bảo toàn động năng.',
            alternatives=[-value, value / 2, 2 * value], m1=m1, m2=m2, v1=v1, v2=v2)
    m1, m2, x1, x2 = [
        (1, 3, 0, 8),
        (4, 2, 1, 7),
        (2, 5, -2, 5),
        (3, 1, 2, 10),
        (2, 3, 0, 10),
        (3, 5, 1, 9),
        (4, 1, 2, 12),
        (5, 2, -1, 6),
        (2, 7, 3, 12),
        (6, 3, -2, 10),
        (7, 1, 0, 16),
        (3, 4, 2, 9),
        (4, 5, -3, 6),
        (5, 3, 1, 17),
    ][variant]
    value = (m1 * x1 + m2 * x2) / (m1 + m2)
    numeric('center_of_mass', '07',
            rf'Hai chất điểm khối lượng ${m1}$ kg và ${m2}$ kg có tọa độ trên Ox lần lượt ${x1}$ m và ${x2}$ m. Tính tọa độ khối tâm của hệ.',
            value, 'm', rf'$x_C=(m_1x_1+m_2x_2)/(m_1+m_2)=({m1}\cdot({x1})+{m2}\cdot{x2})/({m1}+{m2})={fmt(value)}$ m. Tọa độ là trung bình có trọng số theo khối lượng.',
            alternatives=[(x1 + x2) / 2, (m2 * x1 + m1 * x2) / (m1 + m2), abs(x1) + abs(x2)], m1=m1, m2=m2, x1=x1, x2=x2)
    assert len(rows) == 25 and all(row['section'] == 2 for row in rows)
    return rows


def main():
    exams = [create_exam(i) for i in range(3)] + [create_supplement()]
    exams += [create_exercises(i) for i in range(14)]
    total = sum(len(rows) for rows in exams)
    banks = {chapter: [] for chapter in TITLES}
    for rows in exams:
        for row in rows:
            chapter = row['chapter']
            row['number'] = len(banks[chapter]) + 1
            row['id'] = f'{chapter}-{row["number"]}'
            banks[chapter].append(row)

    for chapter, rows in banks.items():
        # Keep theory before exercises in the editable Markdown sources.
        rows.sort(key=lambda q: (q['section'], q['exam'], q['sourceNumber']))
        for number, row in enumerate(rows, 1):
            row['number'] = number
            row['id'] = f'{chapter}-{number}'
        lines = [f'# Bộ câu hỏi: {TITLES[chapter]}', '', f'**Tổng số câu:** {len(rows)}', '',
                 'Biên soạn mới theo các tài liệu trong `deon/`; không phải đề chính thức.',
                 'Mọi số gần đúng được làm tròn đến hai chữ số thập phân.', '']
        for section, title in [(1, 'Phần I. Kiến thức nền tảng'), (2, 'Phần II. Bài tập vận dụng')]:
            lines += [f'## {title}', '']
            for row in rows:
                if row['section'] != section:
                    continue
                lines += [f'**Câu {row["number"]}.** {row["prompt"]}', '']
                lines += [f'{letter}. {option}' for letter, option in zip('ABCD', row['options'])]
                lines += ['']
        lines += ['## Đáp án và giải thích chi tiết', '', '| Câu | Đáp án |', '| --- | --- |']
        lines += [f'| {q["number"]} | {"ABCD"[q["answer"]]} |' for q in rows]
        lines += ['']
        for row in rows:
            lines += [f'- **Câu {row["number"]} ({"ABCD"[row["answer"]]}):** {row["explanation"]}', '']
        (ROOT / 'Cauhoi' / f'{chapter}-{SLUGS[chapter]}.md').write_text('\n'.join(lines), encoding='utf-8')

    presets = [dict(id=f'de-{i + 1:02}', title=f'Đề ôn số {i + 1:02}', duration=60,
                    description=('Theo 25 dạng đề mã 899' if i < 3 else
                                 'Newton · Động lượng · Dạng mở rộng' if i == 3 else
                                 '25 bài tập tính toán · Đủ 7 chủ đề'),
                    questionIds=[q['id'] for q in rows]) for i, rows in enumerate(exams)]
    (ROOT / 'src' / 'exams.json').write_text(json.dumps(presets, ensure_ascii=False, indent=2) + '\n')
    (ROOT / 'tests' / 'physics-cases.json').write_text(json.dumps([q for rows in exams for q in rows], ensure_ascii=False, indent=2) + '\n')
    target = ROOT / 'Dethi'
    target.mkdir(exist_ok=True)
    for preset, rows in zip(presets, exams):
        lines = [f'# Vật lý 1 — {preset["title"]}', '',
                 '**Thời gian: 60 phút · 25 câu · Mỗi câu một phương án đúng.**', '',
                 (f'{preset["description"]}. Đề tự luyện biên soạn mới từ tài liệu trong `deon/`. {len(exams)} đề dùng chung ngân hàng {total} câu.'), '',
                 'Lấy g = 10 m/s²; R = 8,315 J/(mol·K); 1 atm = 101325 Pa. Đổi °C sang K bằng cộng 273,15. Làm tròn kết quả đến hai chữ số thập phân.', '',
                 'Quy ước nhiệt động lực học: Q = ΔU + A, A là công khí thực hiện. Với khí lưỡng nguyên tử, bỏ qua kích thích dao động.', '']
        for number, row in enumerate(rows, 1):
            lines += [f'## Câu {number}', '', row['prompt'], '']
            lines += [f'{letter}. {option}' for letter, option in zip('ABCD', row['options'])]
            lines += ['']
        lines += ['---', '', '## Đáp án nhanh', '', '| Câu | Đáp án |', '| --- | --- |']
        lines += [f'| {i} | {"ABCD"[q["answer"]]} |' for i, q in enumerate(rows, 1)]
        lines += ['', '## Lời giải', '']
        for number, row in enumerate(rows, 1):
            lines += [f'### Câu {number} — {"ABCD"[row["answer"]]}', '', row['explanation'], '']
        (target / f'{preset["id"]}.md').write_text('\n'.join(lines), encoding='utf-8')
    print(f'Generated {total} questions across {len(banks)} topics and {len(exams)} fixed exams (25 questions / 60 minutes).')


if __name__ == '__main__':
    main()
