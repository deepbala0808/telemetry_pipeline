#include<stdio.h>
#include<stdlib.h>
#include<string.h>
#include<unistd.h>//for sleep functions
#include<math.h>//for sine and cosine functions
#include<time.h>//for timestamps

#define DATA_RATE_MS 50 //50ms=20Hz

unsigned char calc_checksum(const char *data)
{
unsigned char checksum=0;
while(*data)
{
checksum^= *data++;
}
return checksum;
}
int main(int argc, char *argv[])
{
if(argc<2)
{
printf("Usage: %s <port_path>\n",argv[0]);
printf("Example: %s /dev/pts/2\n",argv[0]);
return 1;
}
char *port_name = argv[1];
FILE *serial_port =fopen(port_name, "w");
if(serial_port==NULL)
{
perror("Error opening serial port");
return 1;
}
printf("Telemetry transmission started at %s at 20Hz...\n", port_name);
float t=0.0;
unsigned long timestamp_ms=0;
while(1)
{
float ax=sin(t)*9.81;
float ay=cos(t)*.81;
float az=9.81+((float)rand()/(float)(RAND_MAX))*0.2;

float gx=0.1+((float)rand()/(float)(RAND_MAX)*0.05);
float gy=0.0;
float gz=-0.01;

float alt=100.0+t;
float temp=25.0+sin(t/10.0);

char payload[250];
sprintf(payload, "L1,%lu,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f",timestamp_ms, ax, ay, az, gx, gy, gz, alt, temp);
unsigned char chk =calc_checksum(payload);
fprintf(serial_port, "$%s*%02X\n", payload, chk);
fflush(serial_port);
usleep(DATA_RATE_MS*1000);
t+=0.1;
timestamp_ms+=DATA_RATE_MS;
}
fclose(serial_port);
return 0;
}

