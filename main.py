


dt=0.001;
theta=0;
theta_dot=10;#rpm
wdis=3000;#rpm
ts=0;
t=[];
the=[];
theta_dot_dot=0;
theta2=0;
af=0;
af1=0;
af2=0;
erri=0;

while(ts<30)
    kp=0.193;
    kd=0.591;


    err=theta_dot-wdis;

    errd=theta_dot_dot;

    mag=(errd+kp*err);
    af=af-kd*mag-ki*erri;
    erri+=err;



    [theta_dot_dot]=fourstrkcy(theta,af,dt);
    theta_dot+=theta_dot_dot*dt;

    theta=theta+theta_dot*dt+theta_dot_dot*dt*dt*0.5;
    if (theta<0)
      theta=4*pi;
    endif
    if (theta>4*pi)
      theta=0;

    endif
    t=[t,ts];
    the=[the,theta_dot];
    ts+=dt;

endwhile
plot(t,the)
