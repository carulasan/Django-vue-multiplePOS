<template>

     <div class="print_supply" style="font-family: 'Montserrat', sans-serif;">
         <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px" >
            <tbody>
            <tr style="height: 17px;">
                <td style="height: 17px; width: 181px;">&nbsp;</td>
                <td style="height: 17px; width: 189px; text-align:center;margin:auto">
                    <img style="width:50px"  :src="companyInformation[0].image" alt="image" srcset=""/>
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

            <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px" >
            <tbody>
               
            <tr>
                <td style="width: 300px;">&nbsp; ID # : {{ reciept_id }}</td>
                <td style="width: 300px; text-align:right">&nbsp; Prepared By : {{global_preparedby}}</td>
            </tr>
              <tr>
                <td style="width: 300px;">&nbsp;Customer</td>
                <td style="width: 300px; text-align:right">&nbsp; {{ pending_information.customer }}</td>
            </tr>
             <tr>
            <td style="width: 300px;">&nbsp;Date Created </td>
            <td style="width: 300px; text-align:right" >&nbsp; {{ new Date().toString().substr(0,21)}}</td>
            </tr>

            <tr>
                <td style="width: 300px;">&nbsp;Due </td>
                <td style="width: 300px; text-align:right">&nbsp; {{ new Date(pending_information.date_due).toString().substr(0,15) }}</td>
            </tr>
            <tr>
                <td style="width: 300px;">&nbsp;Total </td>
                <td style="width: 300px; text-align:right">&nbsp; &#8369; {{ pending_information.totalAmountOrder }}</td>
            </tr>
            
             <tr>
                <td style="width: 300px;">&nbsp;Deposit  </td>
                <td style="width: 300px; text-align:right">&nbsp; Date Created</td>
            </tr>
            
               <tr   v-for="(item,index) in pending_information.customerDepositList" :key="index">
                  
                     <td style="width: 300px;">&nbsp;   &#8369; {{ item.deposit }} </td>
                      <td style="width: 300px;">&nbsp; {{ new Date(item.date_created).toString().substr(0,15) }}  </td>
                    
                </tr>
            
              <tr>
            <tr>
                <td style="width: 300px; overflow-y : hidden;">&nbsp;*******************</td>
                <td style="width: 300px; text-align:right; overflow-y : hidden;" >&nbsp; *****************</td>
            </tr>
             <tr>
                <td style="width: 300px;">&nbsp;Balance  </td>
                <td style="width: 300px; text-align:right">&nbsp; &#8369; {{ pending_information.balance }}</td>
            </tr>
             <tr>
                <td style="width: 300px;">&nbsp;Status :   </td>
                <td style="width: 300px; text-align:right">&nbsp;<span v-if="pending_information.balance == 0">Paid</span> <span v-else>With Balance</span></td>
            </tr>

   
            </tbody>
            </table>
            <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px" >
            <tbody>
            <tr>
                    <td style="width:20px;">Qty </td>
                      <td style="width:20px;">Price </td>
                    <td style="width: 70px;">Description</td>
                    <td style="width: 40px; text-align:right">Total</td>
                    </tr>
            

               <tr   v-for="(item,index) in customerOrder_for_reciept" :key="index">
                    <td style="width:10px;">&nbsp; {{ item.quantity }}</td>
                      <td style="width:30px;">&nbsp; &#8369; {{ parseInt(item.price) }}</td>
                    <td style="width: 70px;">&nbsp; {{item.product }} </td>
                    <td style="width: 40px; text-align:right">&#8369; {{ item.totalAmmount }}</td>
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
    name: "printable",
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
            'companyInformation',
            'pending_information'
        ])
    },
    
}
</script>
<style lang="scss" >
.print_supply{
     display: none;
}
@media print {
    .print{
            font-family: 'Montserrat', sans-serif;
    }
     
}
</style>