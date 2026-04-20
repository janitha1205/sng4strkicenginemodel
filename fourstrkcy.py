function [theta_dot_dot] = fourstrkcy(theta,af,dt)


  theta_dot_dot=0;
  theta2=0;
  D=0.01;
  L=D*1.4;
  A1=(pi*D*D)/4;%area
  V1=A1*L*0.01
  P1=10^5;#atm pre
  T1=300;%atm temp
  r=L/2;
  mu=0.7;
  gemma=1.4;



  if(theta<= pi)# intake
    P2=P1;
    V2=(r-r*cos(theta))*A1+V1;
    T2=T1;# intake
    theta_dot_dot=0;
  endif
  if((theta>pi)&&(theta<=(2*pi)))#compresion
    V3=(r+r*cos(theta-pi))*A1+V1;
    P3=P1*(((2*r*A1+V1)/V3)^gemma);
    T3=(P3*V3*T1)/(P1*(2*r*A1+V1));#compresion

    F5=P3*A1;
    alpha=asin((r*sin(theta-pi))/L);
    T=F5/(cos(alpha)-mu*sin(alpha));
    dm=theta-alpha;
    if (dm<(pi/2))
      Fw=T*sin(dm);
    else
      Fw=T*cos(dm-(pi/2));
    endif
    I=100;
    theta_dot_dot=-(Fw*r)/I;

  endif
  if((theta>(2*pi))&&(theta<=(3*pi)))#power
    V3=V1;
    P3=P1*(((2*r*A1+V1)/V3)^gemma);
    T3=(P3*V3*T1)/(P1*(2*r*A1+V1));

    dH=(44*(10^6))*af;
    T4=T3+(dH/(54.3*8+41.3*9+32.7*47));
    P4=P3*(T4/T3);#power
    V5=V1+(r-r*cos(theta-2*pi))*A1;
    P5=P4*((V3/V5)^gemma);


    F5=P5*A1;
    alpha=asin((r*sin(theta-2*pi))/L);
    T=F5/(cos(alpha)+mu*sin(alpha));
    dm=3*pi-alpha-theta;
    if (dm>(pi/2))
      Fw=T*cos(dm-(pi/2));
    else
      Fw=T*sin(dm);
    endif
    I=100;
    theta_dot_dot=(Fw*r)/I;
  endif
  if((theta>(3*pi))&&(theta<4*pi))#exhust

  #exhust
     theta_dot_dot=0;
  endif


endfunction
