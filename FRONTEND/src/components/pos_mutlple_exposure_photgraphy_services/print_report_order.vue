<template>

     <div class="print_report_order_information" style="font-family: 'Montserrat', sans-serif; margin-0px;padding:0px;">
         <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px; margin-0px;padding:0px;" >
            <tbody>
            <tr style="height: 17px;">
                <td style="height: 17px; width: 181px;">&nbsp;</td>
                <td style="height: 17px; width: 189px; text-align:center;margin:auto">
                    <img style="width:50px" :src="companyInformation[0].image" alt="image" srcset=""/>
                </td>
                <td style="height: 17px; width: 157px;">&nbsp;</td>
            </tr>
          
            </tbody>
            </table >
              <table style="width: 150px; font-size:7px">
                    <tbody>
                        <tr>
                        <td style="width: 271px; text-align: center; font-weight: bold;">Multiple Exposure</td>
                        </tr>
                        <tr>
                        <td style="width: 271px; text-align: center;">&nbsp; Reciept</td>
                        </tr>

                    </tbody>
            </table>

            <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px ;  text-align:center;" >
            <tbody>
            
            <tr>
                    <td style="width: 80px; text-align:left; ">&nbsp; ID # : {{ report_print_order.id }}</td>
                    <td style="width: 100px; text-align:right">&nbsp; Prepared By : {{report_print_order.preparedBy}}</td>
            </tr>
            <tr>
                    <td style="width: 80px; text-align:left;">&nbsp;Purchase </td>
                    <td style="width: 100px; text-align:right" >&nbsp; <div>Date Created</div> {{ new Date(report_print_order.date_created).toString().substr(0,21)}}</td>
            </tr>
            
            </tbody>
            </table>
            <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px" >
            <tbody>

            <tr>
                    <td style="width:20px;">Qty </td>
                     <td style="width:20px;">Price </td>
                    
                    <td style="width: 180px;">Description</td>
                
                    <td style="width: 50px; text-align:right">Total</td>
            </tr>
            

               <tr v-for="(item,index) in report_print_order.customerListOrder" :key="index">
                    <td style="width:20px;">&nbsp; {{ item.quantity }}</td>
                      <td style="width:20px;">&nbsp; {{ item.price }}</td>
                    
                    <td style="width: 180px;">&nbsp; {{item.product }} </td>
                    
                    <td style="width: 50px; text-align:right">&#8369; {{ parseInt(item.totalAmmount)}}</td>
                </tr>
                <tr >
                    <td style="width:20px;">&nbsp; </td>
                     <td style="width:20px;">&nbsp; </td>
                    <td style="width: 180px; text-align:right">&nbsp; Subtotal : </td>
                    
                    <td style="width: 50px; text-align:right">&#8369; <strong>{{ parseInt(report_print_order.totalAmountOrder)}}</strong></td>
                </tr>
                
                
                  
            
            </tbody>
            
</table>

<table style="width: 150px; font-size:7px">
<tbody>
<tr>
<td style="width: 271px; text-align: center; font-weight: bold;">Thank you!</td>
</tr>
<tr>
<td style="width: 271px; text-align: center;">&nbsp; Terms and Condition</td>
</tr>
<tr>
<td style="width: 271px; text-align: left;">1. At least 60% is required to process the order.</td>
</tr>
<tr>
<td style="width: 271px; text-align: left;">2. Unclaimed jobs beyond 60 days shall be disposed and deposits made shall be forfeited in favor of the company.</td>
</tr>
<tr>
<td style="width: 271px; text-align: left;">3. The company shall not be liable for loses due to fortuitous event and/or acts of god.</td>
</tr>
</tbody>
</table>



     </div>
</template>
<script>
import { mapState } from 'vuex';


export default {
    name: "printable_report_order",
    data() {
        return {
           
        }   
    },
    computed: {
        ...mapState([
            'global_hostname',
            'customerOrder_for_reciept',
            'customer_subtotal_order',
            'global_preparedby',
            'reciept_id',
            'supplies_to_print',
            'report_print_order',
            'companyInformation'
        ])
    },
    
}
</script>
<style lang="scss" >
.print_report_order_information{
      display: none;
}
@media print {
    .print_report_order_information{
            font-family: 'Montserrat', sans-serif;
    }
     
}
</style>