倾斜 W2 的长边也包含空间段
3D 后仍可能有有限长度、短距离的 smearing 依赖 ??


--------------
随着 step
两者都上升，且越来越接近，所以 \(G/AB\) 趋近 1，\(C=G/AB-1\) 下降
需要继续检查 smearing 依赖


----------

2303.09938v3
对于相同的 Wilson 力和规范化，足够小的 \(\rho\) 下，4D stout 与 Wilson flow 的匹配为
\[
\tau=t/a^2\simeq n\rho。
\]
有限 \(\rho\) 时存在修正，不能认为二者精确相同


Wilson flow 连续演化：
\[
\frac{dV_\mu}{d\tau}=-F_\mu[V]\,V_\mu，
\]
其中 \(F_\mu\) 来自 Wilson 作用量对链的导数，包含周围的 staple。

4D stout 则一次走有限的一步：
\[
U_\mu^{(n+1)}
=\exp\!\left[-\rho F_\mu[U^{(n)}]\right]U_\mu^{(n)}。
\]
因此，在相同作用量和规范化下，一次小 \(\rho\) 的 stout，可以看作 flow 的一步近似积分；累计平滑量约为 \(\tau=n\rho\)。有限步长下仍有差异。
