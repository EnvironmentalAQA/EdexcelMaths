"""Mechanics (Paper 3 Section B): kinematics; projectiles; forces and Newton's laws; friction; moments (spec M6-M9).
g = 9.8 m s^-2 throughout; answers to 2 or 3 significant figures as Edexcel asks."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ constant acceleration
    Q("SUV-01", "suvat", title="Accelerating and braking", parts=[
        P(r"A car moves along a straight horizontal road. It accelerates uniformly from 5 m s$^{-1}$ to 25 m s$^{-1}$ in 8 s. Find its acceleration.", 2,
          [r"M1: $25=5+8a$", r"A1: $2.5$ m s$^{-2}$"], d=1),
        P(r"Find the distance travelled in these 8 s.", 2, [r"M1: $s=\frac{1}{2}(5+25) \times 8$", r"A1: $120$ m"], d=1),
        P(r"The car then decelerates uniformly from 25 m s$^{-1}$ to rest in a distance of 50 m. Find the deceleration.", 2, [r"M1: $0=25^2-2a(50)$", r"A1: $6.25$ m s$^{-2}$"], d=1),
    ]),
    Q("SUV-02", "suvat", title="Thrown vertically upwards", parts=[
        P(r"A ball is thrown vertically upwards with speed 14.7 m s$^{-1}$ from a point 2 m above the ground. Find the greatest height of the ball above the ground.", 3,
          [r"M1: $0=14.7^2-2(9.8)s$", r"A1: $s=11.025$", r"A1: $13.0$ m"], d=2),
        P(r"Find the time from projection until the ball hits the ground.", 4,
          [r"M1: $-2=14.7t-4.9t^2$", r"A1: $4.9t^2-14.7t-2=0$", r"M1: Solves the quadratic", r"A1: $3.13$ s"], d=3),
        P(r"State one modelling assumption you have made.", 1, [r"B1: e.g. the ball is a particle; no air resistance; $g$ constant"], d=1),
    ]),
    Q("SUV-03", "suvat", title="A speed–time graph for a train", parts=[
        P(r"A train starts from rest at station $A$. It accelerates uniformly for 30 s to a speed $V$ m s$^{-1}$, travels at this speed for 120 s and then decelerates uniformly for 20 s, coming to rest at station $B$. Sketch a speed–time graph for the journey.", 2,
          [r"B1: Trapezium shape starting and ending at zero", r"B1: Times 30, 150, 170 and $V$ marked"], d=1, draw=6),
        P(r"The distance from $A$ to $B$ is 3.4 km. Find $V$.", 3, [r"M1: Area $=\frac{1}{2}(30)V+120V+\frac{1}{2}(20)V$", r"M1: $145V=3400$", r"A1: $V=23.4$"], d=2),
        P(r"Find the deceleration of the train.", 2, [r"M1: $\frac{V}{20}$", r"A1: $1.17$ m s$^{-2}$"], d=1),
    ]),
    Q("SUV-04", "suvat", title="One car catching another", parts=[
        P(r"Car $A$ passes a point $O$ moving at a constant 20 m s$^{-1}$. At that instant car $B$ starts from rest at $O$ and accelerates at 2.5 m s$^{-2}$ in the same direction. Find the time taken for $B$ to catch $A$.", 3,
          [r"M1: Distances $20t$ and $\frac{1}{2}(2.5)t^2$", r"M1: Equates and solves", r"A1: $t=16$ s"], d=2),
        P(r"Find the distance from $O$ at which $B$ catches $A$.", 1, [r"B1: $320$ m"], d=1),
        P(r"Find the speed of $B$ at this moment.", 1, [r"B1: $40$ m s$^{-1}$"], d=1),
    ]),
    Q("SUV-05", "suvat", title="Constant acceleration in two dimensions", also=["vectors"], parts=[
        P(r"A particle has initial velocity $(2\mathbf{i}-3\mathbf{j})$ m s$^{-1}$ and constant acceleration $(\mathbf{i}+2\mathbf{j})$ m s$^{-2}$. Find its speed when $t=4$", 3,
          [r"M1: $\mathbf{v}=(2\mathbf{i}-3\mathbf{j})+4(\mathbf{i}+2\mathbf{j})$", r"A1: $6\mathbf{i}+5\mathbf{j}$", r"A1: $\sqrt{61}=7.81$ m s$^{-1}$"], d=2),
        P(r"The particle starts at the origin. Find its position vector when $t=4$", 2, [r"M1: $\mathbf{r}=4(2\mathbf{i}-3\mathbf{j})+\frac{1}{2}(16)(\mathbf{i}+2\mathbf{j})$", r"A1: $(16\mathbf{i}+4\mathbf{j})$ m"], d=2),
        P(r"Find the time at which the particle is moving parallel to $\mathbf{i}$.", 2, [r"M1: $\mathbf{j}$-component $-3+2t=0$", r"A1: $t=1.5$ s"], d=2),
    ]),
    # ------------------------------------------------------------------ variable acceleration
    Q("VAR-01", "variable-acc", title="Distance with a change of direction", calc=False, parts=[
        P(r"A particle moves in a straight line so that its velocity at time $t$ s is $v=3t^2-12t+9$ m s$^{-1}$, $t \geq 0$. Find the times at which the particle is at rest.", 2,
          [r"M1: $3(t-1)(t-3)=0$", r"A1: $t=1$ and $t=3$"], d=1),
        P(r"Find the acceleration when $t=2$", 2, [r"M1: $a=6t-12$", r"A1: $0$ m s$^{-2}$"], d=1),
        P(r"Find the total distance travelled between $t=0$ and $t=3$", 4,
          [r"M1: Integrates: $s=t^3-6t^2+9t$", r"M1: Splits at $t=1$: $s(1)=4$, $s(3)=0$", r"A1: Distances 4 and 4", r"A1: $8$ m"], d=3),
    ]),
    Q("VAR-02", "variable-acc", title="From acceleration to displacement", calc=False, parts=[
        P(r"A particle moves in a straight line with acceleration $a=(4-2t)$ m s$^{-2}$. When $t=0$ it is at the origin with velocity 3 m s$^{-1}$. Find an expression for $v$.", 2, [r"M1: Integrates", r"A1: $v=4t-t^2+3$"], d=1),
        P(r"Find the maximum velocity of the particle.", 2, [r"M1: $a=0$ at $t=2$", r"A1: $7$ m s$^{-1}$"], d=2),
        P(r"Find the displacement of the particle from the origin when $t=3$", 3, [r"M1: Integrates $v$", r"A1: $s=2t^2-\frac{t^3}{3}+3t$", r"A1: $18$ m"], d=2),
    ]),
    Q("VAR-03", "variable-acc", title="Position vectors and calculus", parts=[
        P(r"A particle $P$ has position vector $\mathbf{r}=(t^3-6t)\mathbf{i}+(4t^2+1)\mathbf{j}$ metres at time $t$ seconds. Find the velocity of $P$ at time $t$.", 2,
          [r"M1: Differentiates both components", r"A1: $(3t^2-6)\mathbf{i}+8t\mathbf{j}$"], d=1),
        P(r"Find the value of $t$, $t>0$, when $P$ is moving parallel to $\mathbf{j}$.", 2, [r"M1: $3t^2-6=0$", r"A1: $t=\sqrt{2}$"], d=2),
        P(r"Find the magnitude of the acceleration of $P$ when $t=1$", 3, [r"M1: $\mathbf{a}=6t\mathbf{i}+8\mathbf{j}$", r"A1: $6\mathbf{i}+8\mathbf{j}$", r"A1: $10$ m s$^{-2}$"], d=2),
    ]),
    Q("VAR-04", "variable-acc", title="Minimum speed", parts=[
        P(r"A particle has velocity $\mathbf{v}=2t\mathbf{i}+(6-3t)\mathbf{j}$ m s$^{-1}$. When $t=0$ it is at the point with position vector $(4\mathbf{i}+\mathbf{j})$ m. Find its position vector when $t=2$", 4,
          [r"M1: Integrates $\mathbf{v}$", r"A1: $t^2\mathbf{i}+\left(6t-\frac{3}{2}t^2\right)\mathbf{j}$", r"M1: Adds the initial position", r"A1: $8\mathbf{i}+7\mathbf{j}$"], d=2),
        P(r"Find the minimum speed of the particle.", 3, [r"M1: $|\mathbf{v}|^2=4t^2+(6-3t)^2=13t^2-36t+36$", r"M1: Minimises: $t=\frac{18}{13}$", r"A1: $3.33$ m s$^{-1}$"], d=4),
    ]),
    Q("VAR-05", "variable-acc", title="A piecewise velocity", calc=False, parts=[
        P(r"A particle moves in a straight line. Its velocity is $v=t^2$ m s$^{-1}$ for $0 \leq t \leq 3$ and $v=18-3t$ m s$^{-1}$ for $t>3$. Find the acceleration when $t=2$", 1, [r"B1: $4$ m s$^{-2}$"], d=1),
        P(r"Find the time at which the particle comes to rest.", 1, [r"B1: $t=6$"], d=1),
        P(r"Find the total distance travelled from $t=0$ until the particle comes to rest.", 4,
          [r"M1: $\int_0^3 t^2\,\mathrm{d}t=9$", r"M1: $\int_3^6(18-3t)\,\mathrm{d}t$", r"A1: $13.5$", r"A1: $22.5$ m"], d=2),
    ]),
    # ------------------------------------------------------------------ projectiles
    Q("PRJ-01", "projectiles", title="Time of flight, range and height", parts=[
        P(r"A ball is projected from a point on horizontal ground with speed 25 m s$^{-1}$ at an angle of 40° above the horizontal. Find the time of flight.", 3,
          [r"M1: Vertical motion: $0=25\sin 40° \, t-4.9t^2$", r"A1: Correct equation", r"A1: $3.28$ s"], d=2),
        P(r"Find the horizontal distance travelled.", 2, [r"M1: $25\cos 40° \times$ their time", r"A1: $62.8$ m"], d=1),
        P(r"Find the greatest height of the ball.", 2, [r"M1: $0=(25\sin 40°)^2-2(9.8)h$", r"A1: $13.2$ m"], d=2),
    ]),
    Q("PRJ-02", "projectiles", title="Horizontal projection from a cliff", parts=[
        P(r"A stone is thrown horizontally at 12 m s$^{-1}$ from the top of a vertical cliff 30 m above the sea. Find the time taken to reach the sea.", 2, [r"M1: $30=4.9t^2$", r"A1: $2.47$ s"], d=1),
        P(r"Find the distance from the foot of the cliff to where the stone enters the sea.", 1, [r"B1ft: $29.7$ m"], d=1),
        P(r"Find the speed and direction of the stone as it enters the sea.", 4,
          [r"M1: Vertical speed $9.8 \times 2.47=24.2$", r"M1: $\sqrt{12^2+24.2^2}$", r"A1: $27.1$ m s$^{-1}$", r"A1: $63.7°$ below the horizontal"], d=2),
    ]),
    Q("PRJ-03", "projectiles", title="Passing through a given point", parts=[
        P(r"A particle is projected from $O$ with speed $u$ m s$^{-1}$ at an angle $\alpha$ above the horizontal, where $\tan\alpha=\frac{3}{4}$. It passes through the point 24 m horizontally and 6 m vertically from $O$. Find $u$.", 5,
          [r"B1: $\cos\alpha=\frac{4}{5}$, $\sin\alpha=\frac{3}{5}$", r"M1: Horizontal: $24=\frac{4}{5}ut$", r"M1: Vertical: $6=\frac{3}{5}ut-4.9t^2$", r"M1: Eliminates $t$: $6=18-\frac{4410}{u^2}$",
           r"A1: $u=19.2$"], d=4),
        P(r"Find the time taken to reach this point.", 1, [r"B1ft: $1.56$ s"], d=2),
    ]),
    Q("PRJ-04", "projectiles", title="The trajectory equation", parts=[
        P(r"A particle is projected from the origin with speed $u$ at angle $\alpha$ above the horizontal. Show that its path has equation $y=x\tan\alpha-\dfrac{gx^2}{2u^2\cos^2\alpha}$", 4,
          [r"M1: $x=u\cos\alpha\, t$", r"M1: $y=u\sin\alpha\, t-\frac{1}{2}gt^2$", r"M1: Substitutes $t=\frac{x}{u\cos\alpha}$", r"A1*: Correct simplification"], d=3),
        P(r"Hence find the range on horizontal ground when $u=20$ m s$^{-1}$ and $\alpha=45°$", 2, [r"M1: $0=x-\frac{9.8x^2}{400}$", r"A1: $40.8$ m"], d=2),
    ]),
    Q("PRJ-05", "projectiles", title="Clearing a fence", parts=[
        P(r"A ball is hit from a point 1 m above horizontal ground with speed 30 m s$^{-1}$ at 25° above the horizontal. A fence 4 m high stands 50 m away, perpendicular to the plane of motion. Show that the ball clears the fence.", 5,
          [r"M1: Horizontal: $50=30\cos 25° \, t$", r"A1: $t=1.84$", r"M1: Vertical: $y=1+30\sin 25° \, t-4.9t^2$", r"A1: $y=7.74$ m", r"A1: $7.74>4$ so the ball clears the fence"], d=3),
        P(r"State one limitation of the model.", 1, [r"B1: e.g. ignores air resistance / spin; ball treated as a particle"], d=1),
    ]),
    # ------------------------------------------------------------------ forces and Newton's laws
    Q("FOR-01", "forces", title="A car towing a trailer", parts=[
        P(r"A car of mass 1200 kg tows a trailer of mass 400 kg along a straight horizontal road using a light rigid towbar. Resistances to motion are 300 N on the car and 100 N on the trailer. The driving force of the engine is 2000 N. Find the acceleration.", 3,
          [r"M1: Whole system: $2000-300-100=1600a$", r"A1: Correct equation", r"A1: $1$ m s$^{-2}$"], d=1),
        P(r"Find the tension in the towbar.", 3, [r"M1: Trailer: $T-100=400a$", r"A1: Correct equation with their $a$", r"A1: $500$ N"], d=2),
    ]),
    Q("FOR-02", "forces", title="Particles over a pulley", parts=[
        P(r"Particles $A$ and $B$, of masses 3 kg and 5 kg, are attached to the ends of a light inextensible string which passes over a smooth fixed pulley. The system is released from rest with the string taut. Find the acceleration of the particles.", 4,
          [r"M1: Equation for $A$: $T-3g=3a$", r"M1: Equation for $B$: $5g-T=5a$", r"A1: Both correct", r"A1: $a=2.45$ m s$^{-2}$"], d=2),
        P(r"Find the tension in the string.", 2, [r"M1: Substitutes their $a$", r"A1: $36.8$ N"], d=1),
        P(r"$B$ hits the ground after falling 1.2 m and does not rebound. Find the speed of $A$ when $B$ hits the ground.", 2, [r"M1: $v^2=2(2.45)(1.2)$", r"A1: $2.42$ m s$^{-1}$"], d=2),
        P(r"Find the further distance $A$ rises before coming momentarily to rest, assuming it does not reach the pulley.", 2, [r"M1: $0=5.88-2(9.8)s$", r"A1: $0.3$ m"], d=3),
    ]),
    Q("FOR-03", "forces", title="A person in a lift", parts=[
        P(r"A man of mass 75 kg stands in a lift which is accelerating upwards at 1.2 m s$^{-2}$. Find the normal reaction of the floor on the man.", 3, [r"M1: $R-75g=75 \times 1.2$", r"A1: Correct equation", r"A1: $825$ N"], d=1),
        P(r"The lift then moves upwards while decelerating at 0.8 m s$^{-2}$. Find the new reaction.", 2, [r"M1: $75g-R=75 \times 0.8$", r"A1: $675$ N"], d=2),
    ]),
    Q("FOR-04", "forces", title="Resultant force as a vector", parts=[
        P(r"Two forces, $\mathbf{F}_1=(3\mathbf{i}-2\mathbf{j})$ N and $\mathbf{F}_2$, act on a particle of mass 2 kg, giving it an acceleration of $(4\mathbf{i}+6\mathbf{j})$ m s$^{-2}$. Find $\mathbf{F}_2$.", 3,
          [r"M1: $\mathbf{F}_1+\mathbf{F}_2=2(4\mathbf{i}+6\mathbf{j})$", r"A1: $8\mathbf{i}+12\mathbf{j}$", r"A1: $\mathbf{F}_2=(5\mathbf{i}+14\mathbf{j})$ N"], d=1),
        P(r"Find the magnitude of the acceleration.", 2, [r"M1: $\sqrt{4^2+6^2}$", r"A1: $7.21$ m s$^{-2}$"], d=1),
        P(r"Find the angle between the acceleration and the vector $\mathbf{i}$.", 2, [r"M1: $\tan^{-1}\frac{6}{4}$", r"A1: $56.3°$"], d=1),
    ]),
    Q("FOR-05", "forces", title="A particle suspended by two strings", parts=[
        P(r"A particle of weight 20 N hangs in equilibrium from two light strings. One string makes an angle of 30° with the horizontal and the other an angle of 60° with the horizontal. Find the tension in each string.", 6,
          [r"M1: Resolves horizontally: $T_1\cos 30°=T_2\cos 60°$", r"A1: Correct", r"M1: Resolves vertically: $T_1\sin 30°+T_2\sin 60°=20$", r"A1: Correct",
           r"M1: Solves simultaneously", r"A1: $T_1=10$ N, $T_2=17.3$ N"], d=3),
    ]),
    # ------------------------------------------------------------------ friction and inclined planes
    Q("FRI-01", "friction", title="Pulling a box on a rough floor", parts=[
        P(r"A box of mass 5 kg is pulled along a rough horizontal floor by a horizontal force of 25 N. The coefficient of friction is 0.3. Find the friction force.", 2, [r"M1: $F=\mu R=0.3 \times 5g$", r"A1: $14.7$ N"], d=1),
        P(r"Find the acceleration of the box.", 2, [r"M1: $25-14.7=5a$", r"A1: $2.06$ m s$^{-2}$"], d=1),
        P(r"The 25 N force now acts at 30° above the horizontal. Find the new acceleration.", 4,
          [r"M1: Resolves vertically: $R=5g-25\sin 30°$", r"A1: $R=36.5$ N", r"M1: $25\cos 30°-0.3R=5a$", r"A1: $2.14$ m s$^{-2}$"], d=3),
    ]),
    Q("FRI-02", "friction", title="Will it slide?", parts=[
        P(r"A particle of mass $m$ is placed on a rough plane inclined at $\alpha$ to the horizontal, where $\tan\alpha=\frac{3}{4}$. The coefficient of friction is 0.5. Show that the particle will slide down the plane.", 3,
          [r"M1: Component of weight down the plane $\frac{3}{5}mg$ and $R=\frac{4}{5}mg$", r"M1: Maximum friction $0.5 \times \frac{4}{5}mg=0.4mg$", r"A1*: $0.6mg>0.4mg$ so it slides"], d=2),
        P(r"Find the acceleration of the particle.", 3, [r"M1: $\frac{3}{5}mg-0.4mg=ma$", r"A1: $a=0.2g$", r"A1: $1.96$ m s$^{-2}$"], d=2),
    ]),
    Q("FRI-03", "friction", title="Limiting equilibrium on a slope", parts=[
        P(r"A block of mass 4 kg rests on a rough plane inclined at 30°. The coefficient of friction is 0.2. A force $P$ N acts up the line of greatest slope, and the block is on the point of slipping down the plane. Find $P$.", 5,
          [r"M1: $R=4g\cos 30°$", r"M1: Friction acts up the plane: $P+F=4g\sin 30°$", r"M1: $F=0.2R$", r"A1: Correct equation", r"A1: $P=12.8$"], d=3),
        P(r"Find the value of $P$ for which the block is on the point of moving up the plane.", 2, [r"M1: $P=4g\sin 30°+0.2R$", r"A1: $26.4$"], d=3),
    ]),
    Q("FRI-04", "friction", title="Projected up a rough slope", parts=[
        P(r"A particle is projected up a line of greatest slope of a rough plane inclined at 20° with speed 8 m s$^{-1}$. The coefficient of friction is 0.25. Find the deceleration of the particle.", 4,
          [r"M1: $R=mg\cos 20°$", r"M1: $-mg\sin 20°-0.25R=ma$", r"A1: Correct equation", r"A1: $5.65$ m s$^{-2}$"], d=3),
        P(r"Find the distance the particle travels before coming to rest.", 2, [r"M1: $0=64-2(5.65)s$", r"A1: $5.66$ m"], d=2),
        P(r"Determine whether the particle then remains at rest.", 2, [r"M1: Compares $mg\sin 20°=0.342mg$ with $\mu R=0.235mg$", r"A1: Weight component exceeds limiting friction, so it slides back down"], d=3),
    ]),
    Q("FRI-05", "friction", title="Connected particles on a rough table", also=["forces"], parts=[
        P(r"Particle $A$, of mass 2 kg, lies on a rough horizontal table. It is attached by a light inextensible string, which passes over a smooth pulley at the edge of the table, to particle $B$ of mass 3 kg hanging freely. The coefficient of friction between $A$ and the table is 0.4. The system is released from rest. Find the acceleration.", 4,
          [r"M1: $A$: $T-0.4(2g)=2a$", r"M1: $B$: $3g-T=3a$", r"A1: Both correct", r"A1: $a=4.31$ m s$^{-2}$"], d=2),
        P(r"Find the tension in the string.", 2, [r"M1: Substitutes their $a$", r"A1: $16.5$ N"], d=2),
        P(r"Find the magnitude of the force exerted by the string on the pulley.", 2, [r"M1: $\sqrt{T^2+T^2}$", r"A1: $23.3$ N"], d=3),
    ]),
    # ------------------------------------------------------------------ moments
    Q("MOM-01", "moments", title="A plank on two supports", parts=[
        P(r"A uniform plank $AB$, of length 6 m and mass 30 kg, rests horizontally on supports at $C$ and $D$, where $AC=1$ m and $DB=1.5$ m. A child of mass 40 kg stands on the plank 2 m from $A$. Find the reactions at $C$ and $D$.", 5,
          [r"M1: Takes moments about a point", r"A1: e.g. about $C$: $3.5R_D=30g(2)+40g(1)$", r"A1: $R_D=280$ N", r"M1: Resolves vertically", r"A1: $R_C=406$ N"], d=2),
        P(r"The child walks towards $B$. Find the distance from $B$ at which the plank is about to tilt.", 4,
          [r"B1: Tilting about $D$ means $R_C=0$", r"M1: Moments about $D$: $40g \, x=30g(1.5)$", r"A1: $x=1.125$ m beyond $D$", r"A1: $0.375$ m from $B$"], d=3),
    ]),
    Q("MOM-02", "moments", title="A non-uniform rod on strings", parts=[
        P(r"A non-uniform rod $AB$, of length 4 m and mass 10 kg, hangs horizontally from two vertical strings attached at $A$ and $B$. The tension at $A$ is twice the tension at $B$. Find the distance of the centre of mass from $A$.", 5,
          [r"M1: Resolves vertically: $2T+T=10g$", r"A1: $T=\frac{10g}{3}$", r"M1: Moments about $A$: $T \times 4=10g \times x$", r"A1: Correct equation", r"A1: $x=\frac{4}{3}$ m"], d=3),
    ]),
    Q("MOM-03", "moments", title="A ladder against a smooth wall", also=["friction"], parts=[
        P(r"A uniform ladder of length 5 m and mass 20 kg rests with its top against a smooth vertical wall and its foot on rough horizontal ground, 3 m from the wall. The ladder is in limiting equilibrium. Find the coefficient of friction between the ladder and the ground.", 6,
          [r"M1: Resolves vertically: $R=20g$", r"M1: Resolves horizontally: $F=S$", r"M1: Moments about the foot: $S \times 4=20g \times 1.5$", r"A1: $S=7.5g$",
           r"M1: $F=\mu R$", r"A1: $\mu=0.375$"], d=4),
        P(r"State how you have used the fact that the wall is smooth.", 1, [r"B1: No friction at the wall, so the reaction there is horizontal"], d=2),
    ]),
    Q("MOM-04", "moments", title="A hinged rod held by a string", parts=[
        P(r"A uniform rod $AB$, of length 2 m and weight 40 N, is freely hinged at $A$ to a vertical wall. It is held horizontal by a light string attached at $B$ and to a point $C$ on the wall above $A$, with angle $ABC=30°$. Find the tension in the string.", 3,
          [r"M1: Moments about $A$: $T\sin 30° \times 2=40 \times 1$", r"A1: Correct equation", r"A1: $T=40$ N"], d=2),
        P(r"Find the magnitude of the force exerted by the hinge on the rod.", 4,
          [r"M1: Horizontal component $T\cos 30°=34.6$ N", r"M1: Vertical component $40-T\sin 30°=20$ N", r"M1: Combines: $\sqrt{34.6^2+20^2}$", r"A1: $40$ N"], d=3),
    ]),
    Q("MOM-05", "moments", title="A beam about to tip", parts=[
        P(r"A uniform beam $AB$, of length 8 m and mass 50 kg, rests horizontally on supports at $A$ and $C$, where $AC=6$ m. A load of mass $M$ kg is placed at $B$. Find the greatest value of $M$ for which the beam does not tip.", 3,
          [r"M1: Tipping about $C$ with $R_A=0$", r"M1: $50g \times 2=Mg \times 2$", r"A1: $M=50$"], d=2),
        P(r"Given that $M=30$, find the reactions at $A$ and $C$.", 4,
          [r"M1: Moments about $C$: $6R_A+30g(2)=50g(2)$", r"A1: $R_A=65.3$ N", r"M1: Resolves vertically", r"A1: $R_C=719$ N"], d=2),
    ]),
]
