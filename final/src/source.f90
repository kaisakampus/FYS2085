program trajectory
! computing trajectory based on initial conditions in the input file.
  implicit none

! all the parameters and variables
! n is the number of objects
  integer, parameter :: rk=selected_real_kind(15), n=2
  ! nsteps total steps, step is the current, m is the number of steps at which to print
  ! frame is saved every k, nsaved is the total number of saved frames, i is used for loop, countm and countk are counters
  integer :: nsteps, step, m, k, nsaved, i, countm, countk
  ! other variables brought up as we go
  real(rk):: mass(n), x(2,n), v(2,n), a(2,n), anew(2,n), dt, mtot, G

   ! the input file: instructions tell me to use given(?) Jupiter and Sun initial conditions but I cannot find them anywhere so I made them up myself.
   ! Since the Solar System is planar, I will do it simplified 2D.
   ! the format in the input file looks like this:
   ! Jupiter and Sun initial conditions: [(x,y,m,vx,vy,x,y,m,vx,vy)]
   ! I have exactly this one line there:
   ! 0 0 1 0 0 1 0 0.00095511 0.3471168881 0.5327249454
  
  ! declare x and v
  x=0.0_rk
  v=0.0_rk
  open(10, file="../run/input.dat")
  ! the first is the Sun and the second is Jupiter
  read(10,*) x(1,1), x(2,1), mass(1), v(1,1), v(2,1), x(1,2), x(2,2), mass(2), v(1,2), v(2,2)
  close(10)

! this is my preference to have these declarations in the main file
! timestep dt
   dt=0.005_rk
   ! steps is m in the instructions
   ! the data should be stored every k steps
   k=200
   m=1000
   countm=0
   countk=0
   ! total steps, 
   nsteps=10000
   ! G=6.674x10^(11)m^3kg^(-1)s^(-2) normalized so every year is 1/2pi
   G=1.0_rk

  ! compute the center of mass CoM and velocity of CoM
  ! subtract CoM xy and vxvy from each object to keep them at the origin
  mtot = sum(mass)
  do i = 1, 2
     x(i,:) = x(i,:) - sum(mass*x(i,:))/mtot
     v(i,:) = v(i,:) - sum(mass*v(i,:))/mtot
  end do

   ! to plot this simulation later: step, x, y, v will be saved for every k steps
   ! the info will also be printed every m
  open(11, file="../run/output.dat")
  ! starting the count
  nsaved = 0

  ! subroutines start below
  call afunction(a)
  call saveframe(0)
  call printdata(0)

! the painful realization that I need to use subroutines
  ! velocity Verlet algorithm used for each step: (6) new positions, (7) new acceleration, a is replaced by new a.
  ! verlet uses the average of the old and new a in (8). position in (6) is accurate to second order in dt, and everything follows from that.
  do step = 1, nsteps
  ! formula (6) in the instructions file has dt for delta t timestep, a, v and x
     x = x + v*dt +0.5d0*a*dt**2

     ! acceleration subroutine
     ! finding new acceleration based on new positions with formula (7)
     call afunction(anew)
     ! finding new velocity based on new acceleration with formula (8)
     v = v +0.5d0*(a+anew)*dt
     a = anew

   ! if countk reaches k then save
      countk = countk + 1
      if (countk == k) then
         call saveframe(step)
         countk = 0
      end if

   ! if countm reaches m then print
      countm = countm + 1
      if (countm == m) then
         call printdata(step)
         countm = 0
      end if
  end do
  close(11)

contains

  subroutine afunction(acceleration)
  ! computing new acceleration for output file
    real(rk), intent(out) :: acceleration(2,n)
    ! r is the vector between 2 objects, d distance
    real(rk) :: r(2), d
    acceleration = 0.0_rk

   ! find new r and d
   r = x(:,2) - x(:,1)
   d = sqrt(sum(r**2))

   ! using the formula (7) that has r and d in it
   ! Sun
      acceleration(:,1) = G*mass(2)*r/d**3
   ! Jupiter has force in the opposite direction
      acceleration(:,2) = -G*mass(1)*r/d**3
  end subroutine afunction

! the output file will look like this (z=0.0):
! step time
! x1 y1 0.0
! x2 y2 0.0
  subroutine saveframe(a)
   integer, intent(in) :: a
   ! written to file: step, time, positions for Jupiter and Sun
   nsaved = nsaved + 1
   write(11,*) a, a*dt
   write(11,*) x(:,1), 0.0_rk
   write(11,*) x(:,2), 0.0_rk
  end subroutine saveframe

  subroutine printdata(a)
   integer, intent(in) :: a
   print *, "Step:", a, "  Time:", a*dt
   print *, "Frames saved to file:", nsaved
   print *, "Sun:", x(:,1)
   print *, "Jupiter:", x(:,2)
  end subroutine printdata

end program trajectory