// GPL-3.0: JNI adapter; upstream capture implementation remains unchanged.
#include <jni.h>
#include "cross_gl.h"
GLubyte* caputreRGB(int,int,int);
extern "C" JNIEXPORT jobject JNICALL
Java_lab_minecraft_client_CraftCapture_rgb(JNIEnv* env,jclass,int fbo,int w,int h){
    if(w<1||h<1||w>4096||h>4096)return nullptr;
    auto* pixels=caputreRGB(fbo,w,h);
    return env->NewDirectByteBuffer(pixels,static_cast<jlong>(w)*h*3);
}
