module osc_mod
! MADE BY AI
    implicit none
    real(8) :: k, alpha, amp, wf
contains

    ! right-hand side of the ODE pair, mass = 1: y(1)=x, y(2)=v
    function deriv(t, y) result(dy)
        real(8), intent(in) :: t, y(2)
        real(8) :: dy(2)
        dy(1) = y(2)
        dy(2) = -k*y(1) - alpha*y(2) + amp*sin(wf*t)
    end function deriv

    ! one 4th order Runge-Kutta step of length h
    subroutine rk4(t, y, h)
        real(8), intent(in) :: t, h
        real(8), intent(inout) :: y(2)
        real(8) :: k1(2), k2(2), k3(2), k4(2)
        k1 = deriv(t, y)
        k2 = deriv(t + h/2, y + h/2*k1)
        k3 = deriv(t + h/2, y + h/2*k2)
        k4 = deriv(t + h, y + h*k3)
        y = y + h/6*(k1 + 2*k2 + 2*k3 + k4)
    end subroutine rk4

end module osc_mod

program p4
    use osc_mod
    implicit none
    real(8) :: dt, tmax, t, y(2), x0, v0, w, exact
    integer :: i, nsteps
    character(30) :: fname

    print *, "enter k, alpha, A, omega_f, dt, tmax, x0, v0, output file name"
    read (*,*) k, alpha, amp, wf, dt, tmax, x0, v0, fname

    y = [x0, v0]
    w = sqrt(k)
    nsteps = nint(tmax/dt)

    open (10, file=trim(fname))
    do i = 0, nsteps
        t = i*dt
        ! exact solution, valid for critical damping (alpha = 2*sqrt(k), A = 0)
        exact = (x0 + (v0 + w*x0)*t)*exp(-w*t)
        write (10,*) t, y(1), y(2), exact
        call rk4(t, y, dt)
    end do
    close (10)
end program p4