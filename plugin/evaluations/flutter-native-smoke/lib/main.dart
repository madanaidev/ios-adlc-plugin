import 'package:flutter/material.dart';
void main()=>runApp(const NativeFixture());
class NativeFixture extends StatefulWidget {
 const NativeFixture({super.key});
 @override State<NativeFixture> createState()=>_State();
}
class _State extends State<NativeFixture>{
 int count=0;bool liked=false;
 @override Widget build(BuildContext context)=>MaterialApp(debugShowCheckedModeBanner:false,
  home:Scaffold(body:SafeArea(child:Center(child:Column(mainAxisSize:MainAxisSize.min,children:[
   const Text('ADLC synthetic native fixture'),Text('Count: $count'),
   TextButton(key:const ValueKey('increment'),onPressed:()=>setState(()=>count++),child:const Text('Increment')),
   Semantics(toggled:liked,child:TextButton(key:const ValueKey('like'),onPressed:()=>setState(()=>liked=!liked),child:Text(liked?'Unlike':'Like'))),
  ])))));
}
