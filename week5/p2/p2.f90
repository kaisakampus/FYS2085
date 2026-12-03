module tribo_mod
    implicit none

contains
! recursive function calculates numbers in tribonacci sequence n>0
! lowkey had to look it up: https://www.intel.com/content/www/us/en/docs/fortran-compiler/developer-guide-reference/2025-0/result.html
    recursive function tribo(n) result(x)
        integer, intent(in) :: n
        integer :: x

        ! x_1=x_2=x_3=1
        ! x_n=x_(n-1)+x_(n-2)+x_(n-3), n>3
        if (n <= 3) then
            x = 1
        else
            x = tribo(n-1) +tribo(n-2) +tribo(n-3)
        end if
    end function tribo

end module tribo_mod

program p2
    use tribo_mod
    implicit none
    integer :: n
    ! x_n for n = 4..20
    do n = 4, 20
        print *, n, tribo(n)
    end do
end program p2