"""Generate three reproducible practice exams inspired by the supplied PDF."""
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
}
SLUGS = {'01': 'Dong-hoc', '02': 'Cong-nang-luong', '03': 'Vat-ran-quay',
         '04': 'Khi-ly-tuong', '05': 'Nhiet-dong-luc-hoc'}


def fmt(value):
    return f'{value:.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def create_exam(variant):
    rows = []

    def add(kind, chapter, prompt, answer, distractors, explanation, section=2, **verification):
        options = [answer, *distractors]
        assert len(options) == len(set(options)) == 4, (kind, options)
        random.Random(899 + variant * 100 + len(rows)).shuffle(options)
        rows.append(dict(kind=kind, chapter=chapter, prompt=prompt, options=options,
                         answer=options.index(answer), explanation=explanation,
                         section=section, exam=variant + 1, sourceNumber=len(rows) + 1,
                         verification=verification))

    def numeric(kind, chapter, prompt, value, unit, explanation, alternatives=None, **parameters):
        alternatives = alternatives if alternatives is not None else [value / 2, value * 2, -value]
        add(kind, chapter, prompt, f'{fmt(value)} {unit}',
            [f'{fmt(v)} {unit}' for v in alternatives], explanation,
            value=value, unit=unit, parameters=parameters)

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


def main():
    exams = [create_exam(i) for i in range(3)]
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
                 'Biên soạn mới theo dạng đề minh họa mã 899 trong `deon/`; không phải đề chính thức.',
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
                    questionIds=[q['id'] for q in rows]) for i, rows in enumerate(exams)]
    (ROOT / 'src' / 'exams.json').write_text(json.dumps(presets, ensure_ascii=False, indent=2) + '\n')
    (ROOT / 'tests' / 'physics-cases.json').write_text(json.dumps([q for rows in exams for q in rows], ensure_ascii=False, indent=2) + '\n')
    target = ROOT / 'Dethi'
    target.mkdir(exist_ok=True)
    for preset, rows in zip(presets, exams):
        lines = [f'# Vật lý 1 — {preset["title"]}', '',
                 '**Thời gian: 60 phút · 25 câu · Mỗi câu một phương án đúng.**', '',
                 'Đề tự luyện biên soạn mới theo 25 dạng trong đề minh họa mã 899. Các đề dùng chung ngân hàng 75 câu, không phải thêm 75 câu khác.', '',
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
    print('Generated 75 questions across 5 topics and 3 fixed exams (25 questions / 60 minutes).')


if __name__ == '__main__':
    main()
