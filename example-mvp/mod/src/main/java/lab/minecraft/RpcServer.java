package lab.minecraft;

import io.grpc.*;
import io.grpc.stub.ServerCalls;
import io.grpc.netty.shaded.io.grpc.netty.NettyServerBuilder;
import lab.minecraft.rpc.*;
import java.io.File;
import java.net.InetSocketAddress;

public final class RpcServer {
    private Server server;
    public void start(Hub hub) throws Exception {
        var api=ServerServiceDefinition.builder(WorldGrpc.getServiceDescriptor());
        Processor processor=new Processor(hub);
        for(var method:WorldGrpc.getServiceDescriptor().getMethods()){
            @SuppressWarnings("unchecked")
            var typed=(MethodDescriptor<Wire.Request,Wire.Reply>)method;
            api.addMethod(typed,ServerCalls.asyncUnaryCall((request,observer)->{
                String connection=RpcConnections.KEY.get();
                hub.server.execute(()->RpcConnections.run(connection,()->processor.run(typed.getBareMethodName(),request)
                    .whenComplete((reply,error)->{
                        if(error!=null)observer.onError(Status.INTERNAL.withDescription(error.getMessage()).asRuntimeException());
                        else{observer.onNext(reply);observer.onCompleted();}
                    })));
            }));
        }
        String tls=System.getProperty("rl.tls");
        server=NettyServerBuilder.forAddress(new InetSocketAddress("0.0.0.0",Integer.getInteger("rl.port",19443)))
            .useTransportSecurity(new File(tls,"server.pem"),new File(tls,"server.key"))
            .addTransportFilter(new RpcConnections(hub)).intercept(RpcConnections.interceptor()).addService(api.build()).build().start();
        RlMod.LOG.info("RL gRPC TLS listening on {}",server.getPort());
    }
    public void stop(){if(server!=null)server.shutdownNow();}
}
